"""
Additional experiments: controls R7 and R8, SHAP over 25 folds, calibration, subgroups and robustness analyses.

  margins   : equivalence (TOST) at +/-0.0025 and +/-0.01 AUC from the saved fold results
  oof       : refit R1-R3 with the hyperparameters saved per fold (all 4 models), store out-of-fold
              predictions; SHAP over all 25 folds for the best model (Kaggle XGBoost, Framingham LR),
              concept-level and normalised compactness, global and patient-level stability
  calib     : calibration curves and Murphy decomposition of the Brier score (from oof)
  subgroups : AUC and calibration by sex and age band (from oof)
  dca       : decision curve analysis, Framingham logistic regression (from oof)
  gam       : spline logistic regression (additive model) on R1
  abl2      : ablation of R2 (minus CSRI, minus all aggregates, individual factors instead of scores)
  r7r8      : R7 data-driven discretisation (quantile cut-points fitted in the training fold)
              and R8 compact numeric representation (PCA, 7 components), all 4 models
  tuning    : larger tuning budget for XGBoost on Kaggle (R1-R3, first repeat, n_iter 24, 30,000 rows)

Usage: python round3_experiments.py --dataset cardio|framingham --parts margins oof ...
Outputs: results_round3/<dataset>_*.csv
"""
import argparse, itertools, json, os, sys, time
import numpy as np, pandas as pd
from scipy import stats
from sklearn.base import BaseEstimator, TransformerMixin, clone
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import SplineTransformer, StandardScaler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cvd_semantic_experiments as m
import revision_experiments as rv

OUT = "results_round3"
os.makedirs(OUT, exist_ok=True)
DS = None


def path(name):
    return f"{OUT}/{DS}_{name}"


def save(df, name):
    df = pd.DataFrame(df)
    df.to_csv(path(name + ".csv"), index=False)
    print(f"  saved {path(name + '.csv')}", flush=True)
    return df


def append(row, p):
    pd.DataFrame([row]).to_csv(p, mode="a", index=False, header=not os.path.exists(p))


def load(dataset):
    df, y, folds, res_dir = rv.load(dataset)
    if dataset == "framingham":
        ft = m.FRAM_THRESHOLDS
        df["chol_cat"] = np.select([df.totChol < ft["chol"][0], df.totChol < ft["chol"][1]], [0, 1], default=2)
        df["gluc_cat"] = np.select([df.glucose < ft["glucose"][0], df.glucose < ft["glucose"][1]], [0, 1], default=2)
        df["heavy_smoker"] = (df.cigsPerDay >= ft["heavy_smoker_cigs"]).astype(int)
    return df, y, folds, res_dir


def comp_test(a, b, folds):
    """Corrected resampled t-test on per-fold differences a-b (arrays aligned on folds)."""
    d = np.asarray(a) - np.asarray(b)
    tr, te = folds[0]
    mean, t, p, (lo, hi) = m.corrected_ttest(d, len(tr), len(te))
    w = stats.wilcoxon(d).pvalue if np.any(d != 0) else 1.0
    return dict(diff=mean, ci_lo=lo, ci_hi=hi, p=p, p_wilcoxon=w, dz=m.cohens_dz(d))


def add_holm(df, col="p", by=None):
    if by is None:
        df[col + "_holm"] = m.holm(df[col].tolist())
    else:
        df[col + "_holm"] = df.groupby(by)[col].transform(lambda s: pd.Series(m.holm(s.tolist()), index=s.index))
    return df


# ======================================================================= margins
def part_margins(df, y, folds, res_dir):
    res = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    tr, te = folds[0]
    k = len(folds)
    comps = [("R3 Raw+Semantic", "R1 Raw"), ("R4 Raw+Basic semantic", "R1 Raw"),
             ("R5 Raw+Numeric derived", "R1 Raw"), ("R3 Raw+Semantic", "R4 Raw+Basic semantic"),
             ("R3 Raw+Semantic", "R5 Raw+Numeric derived")]
    rows = []
    for margin in (0.0025, 0.005, 0.01):
        for a, b in comps:
            for mod in res.model.unique():
                A = res[(res.representation == a) & (res.model == mod)].sort_values("fold").ROC_AUC.values
                B = res[(res.representation == b) & (res.model == mod)].sort_values("fold").ROC_AUC.values
                d = A - B
                mean, sd = d.mean(), d.std(ddof=1)
                se = np.sqrt((1 / k + len(te) / len(tr))) * sd
                if se == 0:
                    p_tost = 0.0 if abs(mean) < margin else 1.0
                else:
                    p_lo = stats.t.sf((mean + margin) / se, k - 1)
                    p_hi = stats.t.cdf((mean - margin) / se, k - 1)
                    p_tost = max(p_lo, p_hi)
                h = stats.t.ppf(0.95, k - 1) * se
                rows.append(dict(margin=margin, comparison=f"{a[:2]} vs {b[:2]}", model=mod, diff=mean,
                                 ci90_lo=mean - h, ci90_hi=mean + h, p_tost=p_tost))
    out = pd.DataFrame(rows)
    out = add_holm(out, "p_tost", by="margin")
    out["equivalent_holm"] = out.p_tost_holm < 0.05
    save(out, "equivalence_margins")
    print(out.groupby(["margin"]).equivalent_holm.agg(["sum", "count"]))


# ======================================================================= oof + SHAP
def _shap_values(pipe, Xtr, Xte, cols):
    import shap
    clf = pipe.named_steps["clf"]
    Xt = Xte
    for _, step in pipe.steps[:-1]:
        Xt = step.transform(Xt)
    Xt = np.asarray(Xt, dtype=float)
    if isinstance(clf, LogisticRegression):
        bg = Xtr.sample(min(200, len(Xtr)), random_state=m.SEED)
        for _, step in pipe.steps[:-1]:
            bg = step.transform(bg)
        sv = shap.LinearExplainer(clf, np.asarray(bg, dtype=float)).shap_values(Xt)
    else:
        sv = np.asarray(shap.TreeExplainer(clf).shap_values(pd.DataFrame(Xt, columns=cols)))
        if sv.ndim == 3:
            sv = sv[:, :, 1]
    return np.asarray(sv)


def part_oof(df, y, folds, res_dir):
    hp = pd.read_csv(f"{res_dir}/exp1_best_hyperparams.csv")
    base = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    reps = {k: v for k, v in m.representations().items() if k[:2] in ("R1", "R2", "R3")}
    best = "XGBoost" if DS == "cardio" else "LogReg"
    n, R = len(y), 5
    rng = np.random.default_rng(m.SEED)
    patients = np.sort(rng.choice(n, 500, replace=False))            # fixed sample for local stability
    oof_path = path("oof.npz")
    oof = dict(np.load(oof_path)) if os.path.exists(oof_path) else {}
    imp_rows, loc_rows = [], []
    t0 = time.time()
    for mname in ["LogReg", "XGBoost", "DecisionTree", "RandomForest"]:
        for rep, cols in reps.items():
            key = f"{mname}|{rep}"
            if key in oof and not (mname == best):
                continue
            P = np.full((R, n), np.nan)
            for f, (tr, te) in enumerate(folds):
                pr = json.loads(hp[(hp.fold == f) & (hp.model == mname) & (hp.representation == rep)].params.iloc[0])
                pipe = rv.refit(df, y, tr, mname, rep, cols, pr)
                P[f // 5, te] = pipe.predict_proba(df[cols].iloc[te])[:, 1]
                saved = base[(base.fold == f) & (base.model == mname) & (base.representation == rep)].ROC_AUC.iloc[0]
                if abs(roc_auc_score(y[te], P[f // 5, te]) - saved) > 1e-6:
                    print(f"\n  WARNING refit AUC differs {key} fold {f}", flush=True)
                if mname == best:
                    frs = np.random.default_rng(m.SEED + f)
                    te_s = frs.choice(te, min(2000, len(te)), replace=False)
                    pt = np.intersect1d(te, patients)
                    idx = np.concatenate([te_s, pt])
                    sv = _shap_values(pipe, df[cols].iloc[tr], df[cols].iloc[idx], cols)
                    g = np.abs(sv[: len(te_s)]).mean(0)
                    for c, v in zip(cols, g):
                        imp_rows.append(dict(fold=f, representation=rep, feature=c, importance=v))
                    for i, pid in enumerate(pt):
                        for c, v in zip(cols, sv[len(te_s) + i]):
                            loc_rows.append(dict(patient=int(pid), repeat=f // 5, representation=rep, feature=c, shap=v))
            oof[key] = P
            np.savez_compressed(oof_path, **oof)
            print(f"  oof {key} done ({(time.time() - t0) / 60:.1f} min)", flush=True)
    if imp_rows:
        save(imp_rows, "shap_global_folds")
        save(loc_rows, "shap_local_patients")
    shap_summaries(df)


def shap_summaries(df):
    pf = pd.read_csv(path("shap_global_folds.csv"))
    concepts = m.FRAM_CONCEPTS if DS == "framingham" else m.CONCEPTS
    concept_of = {f: c for c, fs in concepts.items() for f in fs}
    pf["concept"] = pf.feature.map(concept_of)
    rows = []
    for rep, g in pf.groupby("representation"):
        mats = g.pivot(index="fold", columns="feature", values="importance")
        cm = g.groupby(["fold", "concept"]).importance.sum().unstack()
        k80, c80 = [], []
        for _, r in mats.iterrows():
            s = r.sort_values(ascending=False); cum = s.cumsum() / s.sum()
            k80.append(int((cum < 0.8).sum() + 1))
        for _, r in cm.iterrows():
            s = r.sort_values(ascending=False); cum = s.cumsum() / s.sum()
            c80.append(int((cum < 0.8).sum() + 1))
        taus = [stats.kendalltau(mats.iloc[i], mats.iloc[j]).statistic
                for i, j in itertools.combinations(range(len(mats)), 2)]
        ctaus = [stats.kendalltau(cm.iloc[i], cm.iloc[j]).statistic
                 for i, j in itertools.combinations(range(len(cm)), 2)]
        first = mats.iloc[:5]
        taus5 = [stats.kendalltau(first.iloc[i], first.iloc[j]).statistic
                 for i, j in itertools.combinations(range(5), 2)]
        rows.append(dict(representation=rep, n_features=mats.shape[1], n_concepts=cm.shape[1],
                         k80_mean=np.mean(k80), k80_sd=np.std(k80, ddof=1), k80_over_p=np.mean(k80) / mats.shape[1],
                         concepts80_mean=np.mean(c80), concepts80_sd=np.std(c80, ddof=1),
                         tau_25folds=np.nanmean(taus), tau_25folds_sd=np.nanstd(taus),
                         tau_first_repeat=np.nanmean(taus5), tau_concepts_25folds=np.nanmean(ctaus)))
    save(rows, "shap_compactness_stability")
    conc = (pf.groupby(["representation", "fold", "concept"]).importance.sum()
              .groupby(level=[0, 1]).transform(lambda s: s / s.sum())
              .groupby(level=[0, 2]).agg(["mean", "std"]).reset_index())
    save(conc, "shap_concept_shares")
    # local (patient-level) stability across the 5 repeats
    lp = pd.read_csv(path("shap_local_patients.csv"))
    out = []
    for rep, g in lp.groupby("representation"):
        taus, top1, top3 = [], [], []
        for pid, gp in g.groupby("patient"):
            mat = gp.assign(a=gp.shap.abs()).pivot(index="repeat", columns="feature", values="a")
            if len(mat) < 2:
                continue
            t = [stats.kendalltau(mat.iloc[i], mat.iloc[j]).statistic for i, j in itertools.combinations(range(len(mat)), 2)]
            taus.append(np.nanmean(t))
            tops = [tuple(r.sort_values(ascending=False).index[:1]) for _, r in mat.iterrows()]
            top1.append(np.mean([a == b for a, b in itertools.combinations(tops, 2)]))
            sets = [set(r.sort_values(ascending=False).index[:3]) for _, r in mat.iterrows()]
            top3.append(np.mean([len(a & b) / 3 for a, b in itertools.combinations(sets, 2)]))
        out.append(dict(representation=rep, n_patients=len(taus), local_tau_mean=np.mean(taus),
                        local_tau_sd=np.std(taus), top1_agreement=np.mean(top1), top3_overlap=np.mean(top3)))
    save(out, "shap_local_stability")


# ======================================================================= calibration / Brier decomposition
def murphy(y, p, bins=10):
    edges = np.linspace(0, 1, bins + 1)
    b = np.clip(np.digitize(p, edges[1:-1]), 0, bins - 1)
    obar = y.mean(); rel = res = 0.0
    for k in range(bins):
        s = b == k
        if s.any():
            rel += s.mean() * (p[s].mean() - y[s].mean()) ** 2
            res += s.mean() * (y[s].mean() - obar) ** 2
    return rel, res, obar * (1 - obar)


def part_calib(df, y, folds, res_dir):
    oof = dict(np.load(path("oof.npz")))
    rows, curve = [], []
    for key, P in oof.items():
        mname, rep = key.split("|")
        for r in range(P.shape[0]):
            p = P[r]
            rel, res, unc = murphy(y, p)
            rows.append(dict(model=mname, representation=rep, repeat=r, brier=np.mean((p - y) ** 2),
                             reliability=rel, resolution=res, uncertainty=unc))
            q = pd.qcut(p, 10, labels=False, duplicates="drop")
            for k in np.unique(q):
                s = q == k
                curve.append(dict(model=mname, representation=rep, repeat=r, decile=int(k),
                                  pred=p[s].mean(), obs=y[s].mean(), n=int(s.sum())))
    d = pd.DataFrame(rows)
    save(d, "brier_decomposition_repeats")
    save(d.groupby(["model", "representation"]).mean(numeric_only=True).drop(columns="repeat").reset_index(),
         "brier_decomposition")
    c = pd.DataFrame(curve).groupby(["model", "representation", "decile"]).mean(numeric_only=True).reset_index()
    save(c.drop(columns="repeat"), "calibration_curves")


# ======================================================================= subgroups
def part_subgroups(df, y, folds, res_dir):
    oof = dict(np.load(path("oof.npz")))
    groups = {"Women": df.gender.values == (1 if DS == "cardio" else 0),
              "Men": df.gender.values == (2 if DS == "cardio" else 1),
              "Age < 50": df.age.values < 50, "Age 50-59": (df.age.values >= 50) & (df.age.values < 60),
              "Age >= 60": df.age.values >= 60}
    rows = []
    for key, P in oof.items():
        mname, rep = key.split("|")
        for gname, mask in groups.items():
            for r in range(P.shape[0]):
                p, yy = P[r][mask], y[mask]
                s, a = rv.calib_slope_intercept(yy, p)
                rows.append(dict(model=mname, representation=rep, subgroup=gname, repeat=r, n=int(mask.sum()),
                                 events=int(yy.sum()), auc=roc_auc_score(yy, p), slope=s, intercept=a,
                                 brier=np.mean((p - yy) ** 2)))
    d = save(rows, "subgroups_repeats")
    sm = d.groupby(["model", "representation", "subgroup"]).agg(
        n=("n", "first"), events=("events", "first"), auc=("auc", "mean"), auc_sd=("auc", "std"),
        slope=("slope", "mean"), intercept=("intercept", "mean"), brier=("brier", "mean")).reset_index()
    # differences to R1 per repeat
    w = d.pivot_table(index=["model", "subgroup", "repeat"], columns="representation", values="auc").reset_index()
    for rep in ["R2 Semantic", "R3 Raw+Semantic"]:
        w[f"d_{rep[:2]}"] = w[rep] - w["R1 Raw"]
    dd = w.groupby(["model", "subgroup"])[["d_R2", "d_R3"]].agg(["mean", "min", "max"])
    dd.columns = ["_".join(c) for c in dd.columns]
    save(sm, "subgroups_summary")
    save(dd.reset_index(), "subgroups_differences")


# ======================================================================= decision curves
def part_dca(df, y, folds, res_dir):
    oof = dict(np.load(path("oof.npz")))
    ths = np.round(np.arange(0.05, 0.41, 0.01), 2)
    rows = []
    n = len(y); prev = y.mean()
    for key, P in oof.items():
        mname, rep = key.split("|")
        if mname != "LogReg":
            continue
        for t in ths:
            nb = []
            for r in range(P.shape[0]):
                pred = P[r] >= t
                tp = np.sum(pred & (y == 1)); fp = np.sum(pred & (y == 0))
                nb.append(tp / n - fp / n * t / (1 - t))
            rows.append(dict(model=mname, representation=rep, threshold=t, net_benefit=np.mean(nb),
                             nb_min=np.min(nb), nb_max=np.max(nb)))
    for t in ths:
        rows.append(dict(model="Treat all", representation="-", threshold=t,
                         net_benefit=prev - (1 - prev) * t / (1 - t)))
        rows.append(dict(model="Treat none", representation="-", threshold=t, net_benefit=0.0))
    save(rows, "decision_curve")


# ======================================================================= tuned fits on custom pipelines
def tuned_fit(pipe, space, Xtr, ytr, rng, n_iter=8, sub=10000):
    idx = np.arange(len(ytr))
    if sub and len(idx) > sub:
        idx = rng.choice(idx, sub, replace=False)
    n_comb = int(np.prod([len(v) for v in space.values()]))
    s = RandomizedSearchCV(pipe, space, n_iter=min(n_iter, n_comb), scoring="roc_auc", random_state=m.SEED,
                           cv=StratifiedKFold(3, shuffle=True, random_state=m.SEED), n_jobs=-1)
    s.fit(Xtr.iloc[idx], ytr[idx])
    pipe.set_params(**s.best_params_)
    pipe.fit(Xtr, ytr)
    return pipe, s.best_params_


def run_custom(df, y, folds, name, configs, models_):
    """configs: {rep_name: (cols, pipe_builder(est, scale) -> Pipeline)}; appends per-fit rows."""
    p = path(name + "_folds.csv")
    done = set()
    if os.path.exists(p):
        q = pd.read_csv(p); done = set(zip(q.fold, q.model, q.representation))
    allm = m.models(-1)
    t0 = time.time(); k = 0
    total = len(folds) * len(configs) * len(models_)
    for f, (tr, te) in enumerate(folds):
        for rep, (cols, builder) in configs.items():
            for mname in models_:
                if (f, mname, rep) in done:
                    continue
                est, space, scale = allm[mname]
                pipe = builder(clone(est), scale)
                rng = np.random.default_rng(m.SEED + 1000 * f)
                pipe, best = tuned_fit(pipe, space, df[cols].iloc[tr], y[tr], rng)
                prob = pipe.predict_proba(df[cols].iloc[te])[:, 1]
                append(dict(fold=f, model=mname, representation=rep, params=json.dumps(best, default=str),
                            **m.metrics(y[te], prob, m.threshold_for(y[tr]))), p)
                k += 1
                print(f"\r  {name}: fold {f + 1}/25, {rep}, {mname} ({(time.time() - t0) / 60:.1f} min)",
                      end="", flush=True)
    print()
    return pd.read_csv(p)


def std_builder(est, scale):
    return Pipeline(([("scale", StandardScaler())] if scale else []) + [("clf", est)])


def compare(res_new, res_dir, folds, pairs, name, metric="ROC_AUC"):
    base = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    allr = pd.concat([base, res_new[base.columns.intersection(res_new.columns)]], ignore_index=True)
    rows = []
    for mod in res_new.model.unique():
        for a, b in pairs:
            A = allr[(allr.model == mod) & (allr.representation == a)].sort_values("fold")[metric].values
            B = allr[(allr.model == mod) & (allr.representation == b)].sort_values("fold")[metric].values
            if len(A) != len(folds) or len(B) != len(folds):
                continue
            rows.append(dict(model=mod, comparison=f"{a} vs {b}", metric=metric,
                             mean_a=A.mean(), mean_b=B.mean(), **comp_test(A, B, folds)))
    out = add_holm(pd.DataFrame(rows))
    save(out, name)
    return out


def summary(res, name):
    mets = ["ROC_AUC", "PR_AUC", "F1", "Brier", "Recall", "Specificity"]
    g = res.groupby(["model", "representation"])[mets]
    s = g.mean().add_suffix("_mean").join(g.std().add_suffix("_sd")).reset_index()
    save(s, name)


# ======================================================================= GAM
def part_gam(df, y, folds, res_dir):
    cont = {"cardio": ["age", "height", "weight", "ap_hi", "ap_lo"],
            "framingham": ["age", "ap_hi", "ap_lo", "bmi", "totChol", "glucose", "cigsPerDay", "heartRate"],
            "nhanes": ["age", "ap_hi", "ap_lo", "bmi", "totChol", "hdl", "hba1c", "cigsPerDay"]}[DS]
    other = [c for c in m.RAW if c not in cont]

    def builder(est, scale):
        ct = ColumnTransformer([("spl", SplineTransformer(n_knots=5, degree=3, knots="quantile"), cont)],
                               remainder="passthrough")
        return Pipeline([("spline", ct), ("scale", StandardScaler()), ("clf", est)])
    res = run_custom(df, y, folds, "gam", {"R1 Spline LR": (cont + other, builder)}, ["LogReg"])
    summary(res, "gam_summary")
    enc = pd.read_csv(f"results_revision/{DS}_encoding_folds.csv")
    print("  encoding file columns:", list(enc.columns)[:12], enc.representation.unique() if "representation" in enc else "")
    compare(res, res_dir, folds, [("R1 Spline LR", "R1 Raw"), ("R1 Spline LR", "R2 Semantic")], "gam_tests")


# ======================================================================= R2 ablation
def part_abl2(df, y, folds, res_dir):
    basic = ["gender", "bp_cat", "bmi_cat", "age_risk"]
    indiv = {"cardio": ["cholesterol", "gluc", "smoke", "alco", "active"],
             "framingham": ["chol_cat", "gluc_cat", "currentSmoker", "heavy_smoker"],
             "nhanes": ["chol_cat", "hdl_low", "gly_cat", "currentSmoker", "heavy_smoker"]}[DS]
    cfgs = {"R2 minus CSRI": (basic + ["metabolic_risk", "lifestyle_risk"], std_builder),
            "R2 minus aggregates": (basic, std_builder),
            "R2 individual factors": (basic + indiv, std_builder)}
    gb = [k for k in m.models(-1) if k.startswith("XGB")][0]
    res = run_custom(df, y, folds, "abl2", cfgs, ["LogReg", gb])
    summary(res, "abl2_summary")
    pairs = [(r, "R2 Semantic") for r in cfgs] + [(r, "R1 Raw") for r in cfgs]
    out = compare(res, res_dir, folds, pairs, "abl2_tests")
    print(out[["model", "comparison", "diff", "ci_lo", "ci_hi", "p_holm"]].round(4).to_string())


# ======================================================================= R7 / R8
class QuantileSemantic(BaseEstimator, TransformerMixin):
    """Same structure as R2, but every cut-point is a quantile of the training fold (no guideline)."""

    def __init__(self, dataset="cardio"):
        self.dataset = dataset

    @staticmethod
    def _q(s, k):
        return np.unique(np.quantile(np.asarray(s, float), np.linspace(0, 1, k + 1)[1:-1]))

    def fit(self, X, y=None):
        X = pd.DataFrame(X)
        self.cuts_ = dict(ap_hi=self._q(X.ap_hi, 4), ap_lo=self._q(X.ap_lo, 4),
                          bmi=self._q(X.bmi, 4), age=self._q(X.age, 3))
        if self.dataset == "framingham":
            self.cuts_["totChol"] = self._q(X.totChol, 3)
            self.cuts_["glucose"] = self._q(X.glucose, 3)
            self.cig_median_ = float(np.median(X.cigsPerDay[X.currentSmoker == 1]))
        if self.dataset == "nhanes":
            self.cuts_["totChol"] = self._q(X.totChol, 3)
            self.cuts_["hba1c"] = self._q(X.hba1c, 3)
            self.cuts_["hdl"] = self._q(X.hdl, 3)
            self.cig_median_ = float(np.median(X.cigsPerDay[X.currentSmoker == 1]))
        return self

    def _cat(self, X, c):
        return np.searchsorted(self.cuts_[c], np.asarray(X[c], float), side="right")

    def transform(self, X):
        X = pd.DataFrame(X)
        bp = np.maximum(self._cat(X, "ap_hi"), self._cat(X, "ap_lo")); bp_max = max(len(self.cuts_["ap_hi"]), len(self.cuts_["ap_lo"]))
        bmi = self._cat(X, "bmi"); bmi_max = len(self.cuts_["bmi"])
        age = self._cat(X, "age"); age_max = len(self.cuts_["age"])
        if self.dataset == "nhanes":
            hdl_low = (np.asarray(X.hdl, float) < self.cuts_["hdl"][0]).astype(int)
            met = self._cat(X, "totChol") + hdl_low + self._cat(X, "hba1c")
            met_max = len(self.cuts_["totChol"]) + 1 + len(self.cuts_["hba1c"])
            life = np.where(X.currentSmoker == 0, 0, np.where(X.cigsPerDay <= self.cig_median_, 1, 2)); life_max = 2
        elif self.dataset == "framingham":
            met = self._cat(X, "totChol") + self._cat(X, "glucose")
            met_max = len(self.cuts_["totChol"]) + len(self.cuts_["glucose"])
            life = np.where(X.currentSmoker == 0, 0, np.where(X.cigsPerDay <= self.cig_median_, 1, 2)); life_max = 2
        else:
            met = (X.cholesterol - 1) + (X.gluc - 1); met_max = 4
            life = X.smoke + X.alco + (1 - X.active); life_max = 3
        csri = np.mean([bp / bp_max, bmi / bmi_max, np.asarray(met) / met_max,
                        np.asarray(life) / life_max, age / age_max], axis=0)
        return np.column_stack([X.gender, bp, bmi, age, met, life, csri]).astype(float)

    def get_feature_names_out(self, input_features=None):
        return np.array(["gender", "bp_q", "bmi_q", "age_q", "metabolic_q", "lifestyle_q", "csri_q"])


def part_r7r8(df, y, folds, res_dir):
    raw = list(m.RAW) + (["bmi"] if DS == "cardio" else [])  # NHANES and Framingham include BMI in RAW

    def r7(est, scale):
        return Pipeline([("sem", QuantileSemantic(DS))] + ([("scale", StandardScaler())] if scale else []) + [("clf", est)])

    def r8(est, scale):
        return Pipeline([("s0", StandardScaler()), ("pca", PCA(7, random_state=m.SEED)),
                         ("scale", StandardScaler()), ("clf", est)])
    cfgs = {"R7 Data-driven categories": (raw, r7), "R8 PCA (7 components)": (list(m.RAW), r8)}
    res = run_custom(df, y, folds, "r7r8", cfgs, list(m.models(-1).keys()))
    summary(res, "r7r8_summary")
    pairs = [("R7 Data-driven categories", "R2 Semantic"), ("R7 Data-driven categories", "R1 Raw"),
             ("R8 PCA (7 components)", "R2 Semantic"), ("R8 PCA (7 components)", "R1 Raw")]
    for met in ["ROC_AUC", "Brier", "F1"]:
        out = compare(res, res_dir, folds, pairs, f"r7r8_tests_{met}", metric=met)
        if met == "ROC_AUC":
            print(out[["model", "comparison", "mean_a", "mean_b", "diff", "ci_lo", "ci_hi", "p_holm"]].round(4).to_string())
    # cut-points actually learned (fold 0) for the paper
    qs = QuantileSemantic(DS).fit(df[raw].iloc[folds[0][0]])
    save([dict(variable=k, cuts=json.dumps(np.round(v, 2).tolist())) for k, v in qs.cuts_.items()], "r7_cutpoints_fold0")


# ======================================================================= larger tuning budget
def part_tuning(df, y, folds, res_dir):
    base = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    gb = [k for k in m.models(-1) if k.startswith("XGB")][0]
    est, space, scale = m.models(-1)[gb]
    reps = {k: v for k, v in m.representations().items() if k[:2] in ("R1", "R2", "R3")}
    p = path("tuning_folds.csv")
    done = set()
    if os.path.exists(p):
        q = pd.read_csv(p); done = set(zip(q.fold, q.representation))
    t0 = time.time()
    for f, (tr, te) in enumerate(folds[:5]):
        for rep, cols in reps.items():
            if (f, rep) in done:
                continue
            rng = np.random.default_rng(m.SEED + 1000 * f)
            pipe, best = tuned_fit(std_builder(clone(est), scale), space, df[cols].iloc[tr], y[tr], rng,
                                   n_iter=24, sub=30000)
            prob = pipe.predict_proba(df[cols].iloc[te])[:, 1]
            auc0 = base[(base.fold == f) & (base.model == gb) & (base.representation == rep)].ROC_AUC.iloc[0]
            append(dict(fold=f, representation=rep, params=json.dumps(best), auc_large_budget=roc_auc_score(y[te], prob),
                        auc_standard_budget=auc0), p)
            print(f"\r  tuning fold {f + 1}/5 {rep} ({(time.time() - t0) / 60:.1f} min)", end="", flush=True)
    print()
    d = pd.read_csv(p)
    w = d.pivot(index="fold", columns="representation", values="auc_large_budget")
    w0 = d.pivot(index="fold", columns="representation", values="auc_standard_budget")
    rows = []
    for rep in w.columns:
        rows.append(dict(representation=rep, auc_standard=w0[rep].mean(), auc_large=w[rep].mean(),
                         gain=(w[rep] - w0[rep]).mean()))
    for rep in ["R2 Semantic", "R3 Raw+Semantic"]:
        rows.append(dict(representation=f"{rep[:2]} - R1 (standard)", gain=(w0[rep] - w0["R1 Raw"]).mean()))
        rows.append(dict(representation=f"{rep[:2]} - R1 (large)", gain=(w[rep] - w["R1 Raw"]).mean()))
    print(save(rows, "tuning_summary").round(4).to_string())


# ======================================================================= concept-based point score
def _points_design(df):
    """One-hot concept indicators (reference level dropped) for the integer point score."""
    if DS == "cardio":
        parts = {"Sex: male": (df.gender == 2).astype(int)}
        cats = {"BP": ("bp_cat", ["normal", "elevated", "stage 1", "stage 2"]),
                "BMI": ("bmi_cat", ["underweight", "normal", "overweight", "obese"]),
                "Age": ("age_risk", ["<45", "45-54", ">=55"]),
                "Cholesterol": ("cholesterol", ["normal", "above normal", "well above normal"]),
                "Glucose": ("gluc", ["normal", "above normal", "well above normal"])}
        flags = {"Smoker": df.smoke, "Alcohol intake": df.alco, "Physically inactive": 1 - df.active}
    elif DS == "nhanes":
        parts = {"Sex: male": df.gender.astype(int)}
        cats = {"BP": ("bp_cat", ["normal", "elevated", "stage 1", "stage 2"]),
                "BMI": ("bmi_cat", ["underweight", "normal", "overweight", "obese"]),
                "Age": ("age_risk", ["<45", "45-54", ">=55"]),
                "Cholesterol": ("chol_cat", ["<200", "200-239", ">=240"]),
                "Glycemia": ("gly_cat", ["HbA1c <5.7", "HbA1c 5.7-6.4", "diabetes"])}
        flags = {"Low HDL": df.hdl_low, "Smoker": df.currentSmoker, "Heavy smoker (>=20/day)": df.heavy_smoker}
    else:
        parts = {"Sex: male": df.gender.astype(int)}
        cats = {"BP": ("bp_cat", ["normal", "elevated", "stage 1", "stage 2"]),
                "BMI": ("bmi_cat", ["underweight", "normal", "overweight", "obese"]),
                "Age": ("age_risk", ["<45", "45-54", ">=55"]),
                "Cholesterol": ("chol_cat", ["<200", "200-239", ">=240"]),
                "Glucose": ("gluc_cat", ["<100", "100-125", ">=126"])}
        flags = {"Smoker": df.currentSmoker, "Heavy smoker (>=20/day)": df.heavy_smoker}
    ref = {"BMI": "normal"}
    for name, (col, labels) in cats.items():
        vals = sorted(df[col].unique())
        base = labels.index(ref[name]) if name in ref else 0
        for v in vals:
            v = int(v)
            if (v - (1 if col in ("cholesterol", "gluc") and DS == "cardio" else 0)) == base:
                continue
            lab = labels[v - (1 if col in ("cholesterol", "gluc") and DS == "cardio" else 0)]
            parts[f"{name}: {lab}"] = (df[col] == v).astype(int)
    parts.update(flags)
    return pd.DataFrame(parts).astype(float)


def part_points(df, y, folds, res_dir):
    X = _points_design(df)
    rows, maxpts = [], 5
    for f, (tr, te) in enumerate(folds):
        rng = np.random.default_rng(m.SEED + 1000 * f)
        est, space, _ = m.models(-1)["LogReg"]
        pipe, best = tuned_fit(Pipeline([("clf", clone(est))]), space, X.iloc[tr], y[tr], rng)
        beta = pipe.named_steps["clf"].coef_[0]
        unit = np.abs(beta).max() / maxpts
        pts = np.round(beta / unit).astype(int)
        s_tr, s_te = X.iloc[tr].values @ pts, X.iloc[te].values @ pts
        cal = LogisticRegression(penalty=None, max_iter=1000).fit(s_tr.reshape(-1, 1), y[tr])
        p_te = cal.predict_proba(s_te.reshape(-1, 1))[:, 1]
        p_lr = pipe.predict_proba(X.iloc[te])[:, 1]
        rows.append(dict(fold=f, model="LogReg", representation="Point score (concepts)",
                         **m.metrics(y[te], p_te, m.threshold_for(y[tr]))))
        rows.append(dict(fold=f, model="LogReg", representation="LR on concept indicators",
                         **m.metrics(y[te], p_lr, m.threshold_for(y[tr]))))
    res = pd.DataFrame(rows)
    res.to_csv(path("points_folds.csv"), index=False)
    summary(res, "points_summary")
    gam = pd.read_csv(path("gam_folds.csv"))
    allres = pd.concat([res, gam[res.columns.intersection(gam.columns)]], ignore_index=True)
    compare(allres, res_dir, folds, [("Point score (concepts)", "R1 Raw"), ("Point score (concepts)", "R2 Semantic"),
                                     ("Point score (concepts)", "LR on concept indicators"),
                                     ("Point score (concepts)", "R1 Spline LR")], "points_tests")
    # illustrative score fitted on all records (for the paper; not for clinical use)
    est, space, _ = m.models(-1)["LogReg"]
    pipe, _ = tuned_fit(Pipeline([("clf", clone(est))]), space, X, y, np.random.default_rng(m.SEED))
    beta = pipe.named_steps["clf"].coef_[0]
    pts = np.round(beta / (np.abs(beta).max() / maxpts)).astype(int)
    tab = pd.DataFrame(dict(item=X.columns, beta=beta, points=pts))
    save(tab, "points_table")
    s_all = X.values @ pts
    cal = LogisticRegression(penalty=None, max_iter=1000).fit(s_all.reshape(-1, 1), y)
    grid = np.arange(s_all.min(), s_all.max() + 1)
    save(pd.DataFrame(dict(score=grid, risk=cal.predict_proba(grid.reshape(-1, 1))[:, 1],
                           n=[int((s_all == g).sum()) for g in grid])), "points_risk")
    print(tab.round(3).to_string())

# ======================================================================= pooled cohort equations (NHANES)
def part_pce(df, y, folds, res_dir):
    from pce import pce_risk
    r = pce_risk(df.age, df.gender == 1, df.race == 4, df.totChol, df.hdl, df.ap_hi, df.BPMeds,
                 df.currentSmoker, df.diabetes)
    r = np.clip(r, 1e-6, 1 - 1e-6)
    lp = np.log(r / (1 - r)).reshape(-1, 1)
    rows = []
    for f, (tr, te) in enumerate(folds):
        cal = LogisticRegression(penalty=None, max_iter=1000).fit(lp[tr], y[tr])
        p_cal = cal.predict_proba(lp[te])[:, 1]
        rows.append(dict(fold=f, model="LogReg", representation="PCE (recalibrated)",
                         **m.metrics(y[te], p_cal, m.threshold_for(y[tr]))))
    res = pd.DataFrame(rows)
    res.to_csv(path("pce_folds.csv"), index=False)
    summary(res, "pce_summary")
    extra = [pd.read_csv(path(n)) for n in ("gam_folds.csv", "points_folds.csv") if os.path.exists(path(n))]
    allres = pd.concat([res] + [e[res.columns.intersection(e.columns)] for e in extra], ignore_index=True)
    pairs = [("PCE (recalibrated)", "R1 Raw"), ("PCE (recalibrated)", "R2 Semantic")]
    if extra:
        pairs += [("PCE (recalibrated)", "Point score (concepts)"), ("PCE (recalibrated)", "R1 Spline LR")]
    out = compare(allres, res_dir, folds, pairs, "pce_tests")
    print(out[["comparison", "mean_a", "mean_b", "diff", "ci_lo", "ci_hi", "p_holm"]].round(4).to_string())
    print("uncalibrated PCE: mean predicted 10-y ASCVD risk", r.mean().round(4), "observed 9-y CVD death", y.mean().round(4))

PARTS = dict(margins=part_margins, oof=part_oof, calib=part_calib, subgroups=part_subgroups, dca=part_dca,
             gam=part_gam, abl2=part_abl2, r7r8=part_r7r8, tuning=part_tuning, points=part_points, pce=part_pce)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=["cardio", "framingham", "nhanes"], required=True)
    ap.add_argument("--parts", nargs="+", required=True)
    a = ap.parse_args()
    DS = a.dataset
    data = load(a.dataset)
    for part in a.parts:
        t = time.time()
        print(f"[{DS}] {part} ...", flush=True)
        PARTS[part](*data)
        print(f"[{DS}] {part} done in {(time.time() - t) / 60:.1f} min", flush=True)
