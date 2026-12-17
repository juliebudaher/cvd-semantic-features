"""
Additional experiments: equivalence tests, encoding, Framingham R2+ and imputation, calibration slope and patient explanations.

  equiv     : equivalence check (TOST via 90% corrected CI vs +/-0.005 AUC) from saved fold results
  encoding  : one-hot vs ordinal encoding of semantic categories, logistic regression (R2, R3)
  r2plus    : Framingham only - R2 plus the raw variables that no semantic feature summarises
  impute    : Framingham only - fold-wise imputation instead of complete-case analysis (R1, R2, R3)
  patients  : Kaggle only - patient-level SHAP explanations, XGBoost R1 vs R2 (fold 0)
  calib     : calibration slope and intercept, refitting R1-R3 with the hyperparameters saved per fold

Usage: python revision_experiments.py --dataset cardio|framingham --parts equiv encoding ...
All outputs go to results_revision/<dataset>_*.csv
"""
import argparse, json, os, sys, time
import numpy as np, pandas as pd
from sklearn.base import clone
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cvd_semantic_experiments as m

OUT = "results_revision"
os.makedirs(OUT, exist_ok=True)
MARGIN = 0.005
CAT_LEVELS = {"bp_cat": 4, "bmi_cat": 4, "age_risk": 3, "metabolic_risk": 5}


def load(dataset):
    if dataset == "framingham":
        m.configure_framingham()
        df, _ = m.clean_framingham(m.load_data("data/framingham.csv"))
        df = m.add_features_framingham(df)
        res_dir = "results_framingham"
    elif dataset == "nhanes":
        m.configure_nhanes()
        df, _ = m.clean_nhanes(pd.read_csv("data/nhanes_cohort.csv"))
        df = m.add_features_nhanes(df)
        res_dir = "results_nhanes"
    else:
        df, _ = m.clean(m.load_data("data/cardio_train.csv"))
        df = m.add_features(df)
        res_dir = "results_cardio"
    y = df.cardio.values
    folds = list(RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=m.SEED).split(df, y))
    return df, y, folds, res_dir


def ttest(d, n_train, n_test, level=0.95):
    k = len(d); mean, var = d.mean(), d.var(ddof=1)
    se = np.sqrt((1 / k + n_test / n_train) * var)
    if se == 0:
        return mean, 1.0, (mean, mean)
    t = mean / se
    p = 2 * stats.t.sf(abs(t), k - 1)
    h = stats.t.ppf(1 - (1 - level) / 2, k - 1) * se
    return mean, p, (mean - h, mean + h)


def save(rows, name, dataset):
    path = f"{OUT}/{dataset}_{name}.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    print(f"  saved {path}")


# ---------------------------------------------------------------- equivalence
def part_equiv(df, y, folds, res_dir, dataset):
    r = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    n_test = len(df) // 5; n_train = len(df) - n_test
    rows = []
    for mo, g in r.groupby("model"):
        pv = g.pivot(index="fold", columns="representation", values="ROC_AUC")
        for a, b in [("R3 Raw+Semantic", "R1 Raw"), ("R4 Raw+Basic semantic", "R1 Raw"),
                     ("R5 Raw+Numeric derived", "R1 Raw"), ("R3 Raw+Semantic", "R4 Raw+Basic semantic"),
                     ("R3 Raw+Semantic", "R5 Raw+Numeric derived"), ("R2 Semantic", "R1 Raw")]:
            d = (pv[a] - pv[b]).values
            mean, _, ci90 = ttest(d, n_train, n_test, 0.90)
            _, _, ci95 = ttest(d, n_train, n_test, 0.95)
            rows.append(dict(model=mo, comparison=f"{a.split()[0]} vs {b.split()[0]}", mean_diff=mean,
                             ci90_low=ci90[0], ci90_high=ci90[1], ci95_low=ci95[0], ci95_high=ci95[1],
                             equivalent=bool(ci90[0] > -MARGIN and ci90[1] < MARGIN)))
    save(rows, "equivalence", dataset)


# ---------------------------------------------------------------- encoding
def onehot(df):
    d = df.copy()
    cats = dict(CAT_LEVELS, lifestyle_risk=int(df.lifestyle_risk.max()) + 1)
    cols = []
    for c, k in cats.items():
        for lvl in range(k):
            name = f"{c}_{lvl}"
            d[name] = (df[c] == lvl).astype(int)
            cols.append(name)
    return d, cols


def part_encoding(df, y, folds, res_dir, dataset):
    d, oh = onehot(df)
    reps = {"R2 Semantic (one-hot)": ["gender"] + oh + ["csri"],
            "R3 Raw+Semantic (one-hot)": m.RAW + oh + ["csri"]}
    est, space, scale = m.models(-1)["LogReg"]
    cfg, rng = m.Cfg(), np.random.default_rng(m.SEED)
    rows = []
    for f, (tr, te) in enumerate(folds):
        for rep, cols in reps.items():
            pipe, _ = m.fit_one(est, space, scale, rep, d[cols].iloc[tr], y[tr], cfg, rng)
            prob = pipe.predict_proba(d[cols].iloc[te])[:, 1]
            rows.append(dict(fold=f, model="LogReg", representation=rep,
                             **m.metrics(y[te], prob, m.threshold_for(y[tr]))))
        print(f"\r  encoding fold {f+1}/25", end="", flush=True)
    print()
    save(rows, "encoding_folds", dataset)
    enc = pd.DataFrame(rows)
    base = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    base = base[base.model == "LogReg"]
    n_test = len(df) // 5; n_train = len(df) - n_test
    srows = []
    for oh_rep, ord_rep in [("R2 Semantic (one-hot)", "R2 Semantic"), ("R3 Raw+Semantic (one-hot)", "R3 Raw+Semantic")]:
        a = enc[enc.representation == oh_rep].set_index("fold")
        b = base[base.representation == ord_rep].set_index("fold")
        r1 = base[base.representation == "R1 Raw"].set_index("fold")
        for met in ["ROC_AUC", "F1", "Brier"]:
            for lab, ref in [("vs ordinal", b), ("vs R1 Raw", r1)]:
                dd = (a[met] - ref[met]).values
                mean, p, ci = ttest(dd, n_train, n_test)
                srows.append(dict(representation=oh_rep, comparison=lab, metric=met,
                                  onehot_mean=a[met].mean(), ref_mean=ref[met].mean(),
                                  mean_diff=mean, ci95_low=ci[0], ci95_high=ci[1], p=p))
    save(srows, "encoding_summary", dataset)


# ---------------------------------------------------------------- R2 plus (Framingham)
def part_r2plus(df, y, folds, res_dir, dataset):
    extra = ["BPMeds", "diabetes", "prevalentHyp", "prevalentStroke", "heartRate"]
    cols = ["gender"] + m.SEMANTIC + extra
    cfg, rng = m.Cfg(), np.random.default_rng(m.SEED)
    rows = []
    for f, (tr, te) in enumerate(folds):
        for mname, (est, space, scale) in m.models(-1).items():
            pipe, _ = m.fit_one(est, space, scale, "R2+", df[cols].iloc[tr], y[tr], cfg, rng)
            prob = pipe.predict_proba(df[cols].iloc[te])[:, 1]
            rows.append(dict(fold=f, model=mname, representation="R2+ Semantic + unsummarised raw",
                             **m.metrics(y[te], prob, m.threshold_for(y[tr]))))
        print(f"\r  r2plus fold {f+1}/25", end="", flush=True)
    print()
    save(rows, "r2plus_folds", dataset)
    a = pd.DataFrame(rows)
    base = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    n_test = len(df) // 5; n_train = len(df) - n_test
    srows = []
    for mo in a.model.unique():
        x = a[a.model == mo].set_index("fold")
        for ref in ["R1 Raw", "R2 Semantic"]:
            r = base[(base.model == mo) & (base.representation == ref)].set_index("fold")
            for met in ["ROC_AUC", "PR_AUC", "Brier"]:
                dd = (x[met] - r[met]).values
                mean, p, ci = ttest(dd, n_train, n_test)
                srows.append(dict(model=mo, comparison=f"R2+ vs {ref.split()[0]}", metric=met,
                                  r2plus_mean=x[met].mean(), ref_mean=r[met].mean(),
                                  mean_diff=mean, ci95_low=ci[0], ci95_high=ci[1], p=p))
    sm = pd.DataFrame(srows)
    sm["p_holm"] = sm.groupby(["metric", "comparison"])["p"].transform(lambda s: m.holm(s.tolist()))
    save(sm.to_dict("records"), "r2plus_summary", dataset)


# ---------------------------------------------------------------- imputation (Framingham)
def part_impute(df_cc, y_cc, folds_cc, res_dir, dataset):
    raw = m.load_data("data/framingham.csv")
    canon = {c.lower(): c for c in m.FRAM_RAW}
    canon.update({"male": "gender", "sysbp": "ap_hi", "diabp": "ap_lo", "bmi": "bmi", "tenyearchd": "cardio"})
    raw = raw.rename(columns={c: canon.get(c.lower(), c) for c in raw.columns})
    needed = m.FRAM_RAW + ["cardio"]
    d = raw[needed].drop_duplicates()
    ok = lambda s, lo, hi: s.isna() | s.between(lo, hi)
    d = d[ok(d.ap_hi, *m.THRESHOLDS["ap_hi_range"]) & ok(d.ap_lo, *m.THRESHOLDS["ap_lo_range"])
          & (d.ap_lo < d.ap_hi) & ok(d.bmi, *m.THRESHOLDS["bmi_range"])].reset_index(drop=True)
    y = d.cardio.values
    print(f"  imputation sample: {len(d)} records, {int(y.sum())} events, "
          f"{int(d[m.FRAM_RAW].isna().any(axis=1).sum())} with missing values")
    folds = list(RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=m.SEED).split(d, y))
    binary = ["BPMeds"]
    cont = [c for c in m.FRAM_RAW if c not in binary]
    reps = {k: v for k, v in m.representations().items() if k[:2] in ("R1", "R2", "R3")}
    cfg, rng = m.Cfg(), np.random.default_rng(m.SEED)
    rows = []
    for f, (tr, te) in enumerate(folds):
        dtr, dte = d.iloc[tr].copy(), d.iloc[te].copy()
        med = dtr[cont].median(); mode = dtr[binary].mode().iloc[0]
        for part in (dtr, dte):
            part[cont] = part[cont].fillna(med)
            part[binary] = part[binary].fillna(mode)
        ftr, fte = m.add_features_framingham(dtr), m.add_features_framingham(dte)
        for rep, cols in reps.items():
            for mname, (est, space, scale) in m.models(-1).items():
                pipe, _ = m.fit_one(est, space, scale, rep, ftr[cols], y[tr], cfg, rng)
                prob = pipe.predict_proba(fte[cols])[:, 1]
                rows.append(dict(fold=f, model=mname, representation=rep,
                                 **m.metrics(y[te], prob, m.threshold_for(y[tr]))))
        print(f"\r  impute fold {f+1}/25", end="", flush=True)
    print()
    save(rows, "impute_folds", dataset)
    a = pd.DataFrame(rows)
    n_test = len(d) // 5; n_train = len(d) - n_test
    srows = []
    for mo in a.model.unique():
        pv = a[a.model == mo].pivot(index="fold", columns="representation", values="ROC_AUC")
        for x, ref in [("R2 Semantic", "R1 Raw"), ("R3 Raw+Semantic", "R1 Raw")]:
            dd = (pv[x] - pv[ref]).values
            mean, p, ci = ttest(dd, n_train, n_test)
            srows.append(dict(model=mo, comparison=f"{x.split()[0]} vs R1", auc_x=pv[x].mean(), auc_r1=pv[ref].mean(),
                              mean_diff=mean, ci95_low=ci[0], ci95_high=ci[1], p=p))
    sm = pd.DataFrame(srows)
    sm["p_holm"] = sm.groupby("comparison")["p"].transform(lambda s: m.holm(s.tolist()))
    sm["n"] = len(d); sm["events"] = int(y.sum())
    save(sm.to_dict("records"), "impute_summary", dataset)


# ---------------------------------------------------------------- refit helpers
def refit(df, y, tr, mname, rep, cols, params):
    est, space, scale = m.models(-1)[mname]
    pipe = m.build_pipeline(clone(est), scale, rep)
    if params:
        pipe.set_params(**params)
    pipe.fit(df[cols].iloc[tr], y[tr])
    return pipe


def calib_slope_intercept(y, p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    lp = np.log(p / (1 - p))
    slope = LogisticRegression(penalty=None, max_iter=1000).fit(lp.reshape(-1, 1), y).coef_[0, 0]
    a = 0.0                                   # calibration-in-the-large: logit(P) = a + lp
    for _ in range(50):
        q = 1 / (1 + np.exp(-(a + lp)))
        step = (y - q).sum() / (q * (1 - q)).sum()
        a += step
        if abs(step) < 1e-10:
            break
    return slope, a


def part_calib(df, y, folds, res_dir, dataset):
    hp = pd.read_csv(f"{res_dir}/exp1_best_hyperparams.csv")
    base = pd.read_csv(f"{res_dir}/exp1_fold_results.csv")
    reps = {k: v for k, v in m.representations().items() if k[:2] in ("R1", "R2", "R3")}
    path = f"{OUT}/{dataset}_calibration_folds.csv"
    done = set()
    if os.path.exists(path):
        p0 = pd.read_csv(path); done = set(zip(p0.fold, p0.model, p0.representation))
    order = ["LogReg", "XGBoost", "DecisionTree", "RandomForest"]
    t0 = time.time()
    for mname in order:
        for f, (tr, te) in enumerate(folds):
            for rep, cols in reps.items():
                if (f, mname, rep) in done:
                    continue
                pr = hp[(hp.fold == f) & (hp.model == mname) & (hp.representation == rep)].params.iloc[0]
                pipe = refit(df, y, tr, mname, rep, cols, json.loads(pr))
                prob = pipe.predict_proba(df[cols].iloc[te])[:, 1]
                s, a = calib_slope_intercept(y[te], prob)
                auc_saved = base[(base.fold == f) & (base.model == mname) & (base.representation == rep)].ROC_AUC.iloc[0]
                row = dict(fold=f, model=mname, representation=rep, slope=s, intercept=a,
                           auc_refit=m.roc_auc_score(y[te], prob), auc_saved=auc_saved)
                pd.DataFrame([row]).to_csv(path, mode="a", index=False, header=not os.path.exists(path))
            print(f"\r  calib {mname} fold {f+1}/25 ({(time.time()-t0)/60:.1f} min)", end="", flush=True)
        print()
    c = pd.read_csv(path)
    print("  max |AUC refit - saved| =", float((c.auc_refit - c.auc_saved).abs().max()))
    sm = c.groupby(["model", "representation"]).agg(slope_mean=("slope", "mean"), slope_sd=("slope", "std"),
                                                    intercept_mean=("intercept", "mean"), intercept_sd=("intercept", "std")).reset_index()
    save(sm.to_dict("records"), "calibration_summary", dataset)


# ---------------------------------------------------------------- patient-level explanations
def part_patients(df, y, folds, res_dir, dataset):
    import shap
    hp = pd.read_csv(f"{res_dir}/exp1_best_hyperparams.csv")
    tr, te = folds[0]
    reps = {k: v for k, v in m.representations().items() if k[:2] in ("R1", "R2")}
    models_, probs, sv = {}, {}, {}
    for rep, cols in reps.items():
        pr = json.loads(hp[(hp.fold == 0) & (hp.model == "XGBoost") & (hp.representation == rep)].params.iloc[0])
        pipe = refit(df, y, tr, "XGBoost", rep, cols, pr)
        clf = pipe.named_steps["clf"]
        X = df[cols].iloc[te]
        probs[rep] = pipe.predict_proba(X)[:, 1]
        sv[rep] = shap.TreeExplainer(clf).shap_values(X)
    p1, p2 = probs["R1 Raw"], probs["R2 Semantic"]
    yt = y[te]
    idx_te = np.arange(len(te))
    picks = {}
    cand = idx_te[yt == 1]                    # patient with CVD with the highest summed risk
    picks["High-risk patient (CVD present)"] = cand[np.argmax(p1[cand] + p2[cand])]
    cand = idx_te[yt == 0]                    # patient without CVD with the lowest summed risk
    picks["Low-risk patient (no CVD)"] = cand[np.argmin(p1[cand] + p2[cand])]
    cand = idx_te[(np.abs(p1 - 0.5) < 0.1)]
    picks["Borderline patient"] = cand[np.argmax(np.abs(p1[cand] - p2[cand]))] if len(cand) else 0
    rows = []
    for lab, i in picks.items():
        rec = df.iloc[te[i]]
        for rep, cols in reps.items():
            vals = sv[rep][i]
            order = np.argsort(-np.abs(vals))
            for rank, j in enumerate(order):
                rows.append(dict(patient=lab, outcome=int(yt[i]), representation=rep, prob=float(probs[rep][i]),
                                 rank=rank + 1, feature=cols[j], value=float(rec[cols[j]]), shap=float(vals[j]),
                                 n_features=len(cols)))
    save(rows, "patient_explanations", dataset)
    # raw record for the paper text
    raw_cols = ["age", "gender", "height", "weight", "bmi", "ap_hi", "ap_lo", "cholesterol", "gluc",
                "smoke", "alco", "active"] + m.SEMANTIC
    save([dict(patient=lab, **{c: float(df.iloc[te[i]][c]) for c in raw_cols}) for lab, i in picks.items()],
         "patient_records", dataset)


PARTS = dict(equiv=part_equiv, encoding=part_encoding, r2plus=part_r2plus, impute=part_impute,
             patients=part_patients, calib=part_calib)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=["cardio", "framingham", "nhanes"], required=True)
    ap.add_argument("--parts", nargs="+", required=True)
    a = ap.parse_args()
    data = load(a.dataset)
    for p in a.parts:
        t = time.time()
        print(f"[{a.dataset}] {p} ...", flush=True)
        PARTS[p](*data, a.dataset)
        print(f"[{a.dataset}] {p} done in {(time.time()-t)/60:.1f} min", flush=True)
