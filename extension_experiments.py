"""
Pre-specified extension analyses (analysis plan written on 1 Dec 2026, before these analyses were run)
  privacy   : H6 re-identification risk (uniqueness, k-anonymity) of R1 vs R2
  noise     : H7 robustness to simulated measurement error (R1, R2, R3; LR and XGBoost)
  transport : H5 transportability across datasets (T1 raw common, T2 concepts common, T3 concepts harmonized)
Usage: python extension_experiments.py --parts privacy noise transport
Outputs: results_extension/*.csv
"""
import argparse, json, os, sys, time
import numpy as np, pandas as pd
from sklearn.base import clone
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cvd_semantic_experiments as m
import revision_experiments as rv
from round3_experiments import tuned_fit, std_builder

OUT = "results_extension"
os.makedirs(OUT, exist_ok=True)
DATASETS = ["cardio", "framingham", "nhanes"]
LABEL = {"cardio": "Kaggle", "framingham": "Framingham", "nhanes": "NHANES"}
FEATS = {"cardio": m.add_features, "framingham": m.add_features_framingham, "nhanes": m.add_features_nhanes}


def load(ds):
    df, y, folds, res_dir = rv.load(ds)          # also switches the module configuration
    return df, y, folds, res_dir, list(m.RAW), dict(m.representations())


# ======================================================================= H6 privacy
def classes(df, cols):
    size = df.groupby(cols, dropna=False)[cols[0]].transform("size")
    return dict(unique_pct=100 * (size == 1).mean(), k_lt5_pct=100 * (size < 5).mean(),
                median_class=float(size.median()), n_profiles=int(df[cols].drop_duplicates().shape[0]))


def part_privacy():
    rows = []
    for ds in DATASETS:
        df, y, folds, res_dir, raw, reps = load(ds)
        d = df.copy()
        if ds == "cardio":
            d["age"] = (d.age).round(0)                 # age in whole years, as usually released
        for rep in ["R1 Raw", "R2 Semantic"]:
            rows.append(dict(dataset=LABEL[ds], representation=rep, n=len(d), n_features=len(reps[rep]),
                             **classes(d, reps[rep])))
    out = pd.DataFrame(rows)
    out.to_csv(f"{OUT}/privacy.csv", index=False)
    print(out.round(2).to_string())


# ======================================================================= H7 measurement noise
LEVELS = {"low": 1, "moderate": 2, "high": 4}       # multiples of the base SDs below
BASE = dict(ap_hi=2.5, ap_lo=1.5, bmi=0.5, height=1.0, weight=0.5, hba1c=0.1)   # absolute SDs
CV = dict(totChol=0.03, glucose=0.03, hdl=0.03)                                   # coefficients of variation


def add_noise(d, ds, level, rng):
    d = d.copy(); f = LEVELS[level]
    for c, sd in BASE.items():
        if c in d and not (ds == "cardio" and c == "bmi"):
            d[c] = d[c] + rng.normal(0, sd * f, len(d))
    for c, cv in CV.items():
        if c in d:
            d[c] = d[c] * (1 + rng.normal(0, cv * f, len(d)))
    if ds == "cardio":
        d["bmi"] = d.weight / (d.height / 100) ** 2
    return FEATS[ds](d)


def part_noise():
    rows = []
    for ds in DATASETS:
        df, y, folds, res_dir, raw, reps = load(ds)
        hp = pd.read_csv(f"{res_dir}/exp1_best_hyperparams.csv")
        base_cols = [c for c in df.columns if c in set(raw) | {"cardio", "race", "cycle", "glucose", "totChol",
                                                             "hdl", "hba1c", "height", "weight", "bmi"}]
        t0 = time.time()
        for f, (tr, te) in enumerate(folds[:5]):
            for mname in ["LogReg", "XGBoost"]:
                for rep in ["R1 Raw", "R2 Semantic", "R3 Raw+Semantic"]:
                    cols = reps[rep]
                    pr = json.loads(hp[(hp.fold == f) & (hp.model == mname) & (hp.representation == rep)].params.iloc[0])
                    pipe = rv.refit(df, y, tr, mname, rep, cols, pr)
                    clean = roc_auc_score(y[te], pipe.predict_proba(df[cols].iloc[te])[:, 1])
                    for level in LEVELS:
                        for draw in range(10):
                            rng = np.random.default_rng(10_000 * f + 100 * draw + list(LEVELS).index(level))
                            noisy = add_noise(df.iloc[te][base_cols], ds, level, rng)
                            auc = roc_auc_score(y[te], pipe.predict_proba(noisy[cols])[:, 1])
                            rows.append(dict(dataset=LABEL[ds], fold=f, model=mname, representation=rep,
                                             level=level, draw=draw, auc_clean=clean, auc_noisy=auc,
                                             loss=clean - auc))
            print(f"  noise {ds} fold {f + 1}/5 ({(time.time() - t0) / 60:.1f} min)", flush=True)
    d = pd.DataFrame(rows)
    d.to_csv(f"{OUT}/noise_draws.csv", index=False)
    s = (d.groupby(["dataset", "model", "representation", "level"])
           .agg(auc_clean=("auc_clean", "mean"), auc_noisy=("auc_noisy", "mean"),
                loss=("loss", "mean"), loss_sd=("loss", "std")).reset_index())
    # paired comparison of losses (R2 - R1, R3 - R1) per dataset/model/level: mean over folds and draws,
    # with an interval from the fold-level means (5 folds)
    comp = []
    for (dsl, mo, lv), g in d.groupby(["dataset", "model", "level"]):
        fm = g.groupby(["representation", "fold"]).loss.mean().unstack(0)
        for rep in ["R2 Semantic", "R3 Raw+Semantic"]:
            diff = fm[rep] - fm["R1 Raw"]
            se = diff.std(ddof=1) / np.sqrt(len(diff))
            comp.append(dict(dataset=dsl, model=mo, level=lv, comparison=f"{rep[:2]} - R1 (AUC loss)",
                             diff=diff.mean(), lo=diff.mean() - 2.776 * se, hi=diff.mean() + 2.776 * se))
    s.to_csv(f"{OUT}/noise_summary.csv", index=False)
    pd.DataFrame(comp).to_csv(f"{OUT}/noise_comparisons.csv", index=False)
    print(s.round(4).to_string())
    print(pd.DataFrame(comp).round(4).to_string())


# ======================================================================= H5 transportability
def harmonize(ds):
    df, y, folds, res_dir, raw, reps = load(ds)
    h = pd.DataFrame(index=df.index)
    h["age"] = df.age
    h["male"] = (df.gender == 2).astype(int) if ds == "cardio" else df.gender.astype(int)
    h["sbp"], h["dbp"], h["bmi"] = df.ap_hi, df.ap_lo, df.bmi
    h["bp_cat"], h["bmi_cat"], h["age_risk"] = df.bp_cat, df.bmi_cat, df.age_risk
    if ds == "cardio":
        h["smoker"] = df.smoke
        h["chol_cat"] = df.cholesterol - 1                 # dataset categories normal / above / well above
        h["gly_cat"] = df.gluc - 1
    else:
        h["smoker"] = df.currentSmoker
        h["cigsPerDay"] = df.cigsPerDay
        h["heavy_smoker"] = (df.cigsPerDay >= 20).astype(int)
        h["totChol"], h["BPMeds"], h["diabetes"] = df.totChol, df.BPMeds, df.diabetes
        h["chol_cat"] = np.select([df.totChol < 200, df.totChol < 240], [0, 1], default=2)
        if ds == "framingham":
            h["gly_cat"] = np.where(df.diabetes == 1, 2, np.select([df.glucose < 100, df.glucose < 126], [0, 1], default=2))
        else:
            h["gly_cat"] = df.gly_cat
    return h, y


SETS = {
    "pair_inc": dict(T1=["age", "male", "sbp", "dbp", "bmi", "smoker", "cigsPerDay", "totChol", "BPMeds", "diabetes"],
                     T2=["male", "age_risk", "bp_cat", "bmi_cat", "smoker", "heavy_smoker", "chol_cat", "BPMeds", "diabetes"],
                     T3=["male", "age_risk", "bp_cat", "bmi_cat", "smoker", "heavy_smoker", "chol_cat", "BPMeds", "gly_cat"]),
    "pair_kaggle": dict(T1=["age", "male", "sbp", "dbp", "bmi", "smoker"],
                        T2=["male", "age_risk", "bp_cat", "bmi_cat", "smoker"],
                        T3=["male", "age_risk", "bp_cat", "bmi_cat", "smoker", "chol_cat", "gly_cat"]),
}
PAIRS = [("nhanes", "framingham", "pair_inc"), ("framingham", "nhanes", "pair_inc"),
         ("cardio", "nhanes", "pair_kaggle"), ("nhanes", "cardio", "pair_kaggle"),
         ("cardio", "framingham", "pair_kaggle"), ("framingham", "cardio", "pair_kaggle")]


def boot_diff(y, pa, pb, n=1000, seed=7):
    rng = np.random.default_rng(seed); idx = np.arange(len(y)); out = []
    for _ in range(n):
        b = rng.choice(idx, len(idx), replace=True)
        if y[b].min() == y[b].max():
            continue
        out.append(roc_auc_score(y[b], pa[b]) - roc_auc_score(y[b], pb[b]))
    return np.percentile(out, [2.5, 97.5])


def part_transport():
    H = {ds: harmonize(ds) for ds in DATASETS}
    allm = m.models(-1)
    rows, preds = [], {}
    t0 = time.time()
    # internal reference: 5-fold CV on each target with each harmonized set
    internal = {}
    for ds in DATASETS:
        h, y = H[ds]
        for setname in SETS:
            for tname, cols in SETS[setname].items():
                if not set(cols) <= set(h.columns):
                    continue
                for mname in ["LogReg", "XGBoost"]:
                    est, space, scale = allm[mname]
                    aucs = []
                    for f, (tr, te) in enumerate(StratifiedKFold(5, shuffle=True, random_state=m.SEED).split(h, y)):
                        pipe, _ = tuned_fit(std_builder(clone(est), scale), space, h[cols].iloc[tr], y[tr],
                                            np.random.default_rng(m.SEED + f))
                        aucs.append(roc_auc_score(y[te], pipe.predict_proba(h[cols].iloc[te])[:, 1]))
                    internal[(ds, setname, tname, mname)] = float(np.mean(aucs))
        print(f"  internal {ds} done ({(time.time() - t0) / 60:.1f} min)", flush=True)
    for src, tgt, setname in PAIRS:
        hs, ys = H[src]; ht, yt = H[tgt]
        for mname in ["LogReg", "XGBoost"]:
            est, space, scale = allm[mname]
            for tname, cols in SETS[setname].items():
                pipe, best = tuned_fit(std_builder(clone(est), scale), space, hs[cols], ys, np.random.default_rng(m.SEED))
                p = pipe.predict_proba(ht[cols])[:, 1]
                preds[(src, tgt, mname, tname)] = p
                ext = roc_auc_score(yt, p)
                inn = internal[(tgt, setname, tname, mname)]
                rows.append(dict(source=LABEL[src], target=LABEL[tgt], model=mname, representation=tname,
                                 features=len(cols), external_auc=ext, internal_auc_target=inn,
                                 transport_loss=inn - ext))
        print(f"  {src} -> {tgt} done ({(time.time() - t0) / 60:.1f} min)", flush=True)
    res = pd.DataFrame(rows)
    comp = []
    for (src, tgt, mname), g in res.groupby(["source", "target", "model"], sort=False):
        s_ = [k for k, v in LABEL.items() if v == src][0]; t_ = [k for k, v in LABEL.items() if v == tgt][0]
        yt = H[t_][1]
        for a, b in [("T2", "T1"), ("T3", "T1"), ("T3", "T2")]:
            pa, pb = preds[(s_, t_, mname, a)], preds[(s_, t_, mname, b)]
            lo, hi = boot_diff(yt, pa, pb)
            ga, gb = g.set_index("representation").loc[a], g.set_index("representation").loc[b]
            comp.append(dict(source=src, target=tgt, model=mname, comparison=f"{a} vs {b}",
                             external_diff=ga.external_auc - gb.external_auc, ci_lo=lo, ci_hi=hi,
                             transport_loss_diff=ga.transport_loss - gb.transport_loss))
    res.to_csv(f"{OUT}/transport.csv", index=False)
    pd.DataFrame(comp).to_csv(f"{OUT}/transport_comparisons.csv", index=False)
    print(res.round(4).to_string()); print(pd.DataFrame(comp).round(4).to_string())


PARTS = dict(privacy=part_privacy, noise=part_noise, transport=part_transport)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--parts", nargs="+", required=True)
    for p in ap.parse_args().parts:
        t = time.time(); print(f"[{p}] ...", flush=True); PARTS[p](); print(f"[{p}] done in {(time.time() - t) / 60:.1f} min", flush=True)
