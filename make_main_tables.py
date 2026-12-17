"""Generate the main-text result tables (markdown) directly from the result files."""
import json, os
import numpy as np, pandas as pd

DS = [("cardio", "Kaggle", "results_cardio"), ("framingham", "Framingham", "results_framingham"),
      ("nhanes", "NHANES", "results_nhanes")]
MODELS = ["LogReg", "DecisionTree", "RandomForest", "XGBoost"]
MN = {"LogReg": "LR", "DecisionTree": "DT", "RandomForest": "RF", "XGBoost": "XGB"}
REP = {"R1 Raw": "R1 Raw", "R2 Semantic": "R2 Semantic only", "R3 Raw+Semantic": "R3 Raw + semantic",
       "R4 Raw+Basic semantic": "R4 Raw + basic semantic", "R5 Raw+Numeric derived": "R5 Raw + numeric derived",
       "R6 Raw+Auto interactions": "R6 Raw + interactions", "R7 Data-driven categories": "R7 Data-driven categories",
       "R8 PCA (7 components)": "R8 Compact numeric (PCA)"}
out = []


def allfolds(ds, rd):
    a = pd.read_csv(f"{rd}/exp1_fold_results.csv")
    b = pd.read_csv(f"results_round3/{ds}_r7r8_folds.csv")
    return pd.concat([a, b[a.columns.intersection(b.columns)]], ignore_index=True)


# Table 5: AUC
out.append("**Table 5.** ROC-AUC of the eight representations (mean ± SD over the 25 folds). LR, logistic regression; DT, decision tree; RF, random forest; XGB, XGBoost.\n")
out.append("| Dataset | Representation | LR | DT | RF | XGB |\n| --- | --- | --- | --- | --- | --- |")
for ds, lab, rd in DS:
    r = allfolds(ds, rd)
    g = r.groupby(["representation", "model"]).ROC_AUC.agg(["mean", "std"])
    for i, rep in enumerate(REP):
        cells = " | ".join(f"{g.loc[(rep, m), 'mean']:.3f} ± {g.loc[(rep, m), 'std']:.3f}" for m in MODELS)
        out.append(f"| {lab if i == 0 else ''} | {REP[rep]} | {cells} |")
out.append("")

# Table 6: key differences
out.append("**Table 6.** Differences in ROC-AUC between representations: mean [95% CI] from the corrected resampled t-test. \\* significant after Holm correction (p < 0.05).\n")
out.append("| Dataset | Comparison | LR | DT | RF | XGB |\n| --- | --- | --- | --- | --- | --- |")
for ds, lab, rd in DS:
    st = pd.read_csv(f"{rd}/exp2_statistical_tests.csv"); st = st[st.metric == "ROC_AUC"]
    r7 = pd.read_csv(f"results_round3/{ds}_r7r8_tests_ROC_AUC.csv")
    rows = [("R3 vs R1", lambda m: st[(st.model == m) & (st.comparison == "R3 Raw+Semantic vs R1 Raw")], "st"),
            ("R2 vs R1", lambda m: st[(st.model == m) & (st.comparison == "R2 Semantic vs R1 Raw")], "st"),
            ("R7 vs R2", lambda m: r7[(r7.model == m) & (r7.comparison == "R7 Data-driven categories vs R2 Semantic")], "r7"),
            ("R8 vs R2", lambda m: r7[(r7.model == m) & (r7.comparison == "R8 PCA (7 components) vs R2 Semantic")], "r7")]
    for i, (name, f, kind) in enumerate(rows):
        cells = []
        for m in MODELS:
            x = f(m).iloc[0]
            if kind == "st":
                d, lo, hi, p = x.mean_diff, x.ci95_low, x.ci95_high, x.p_holm
            else:
                d, lo, hi, p = x["diff"], x.ci_lo, x.ci_hi, x.p_holm
            cells.append(f"{d:+.4f} [{lo:+.4f}, {hi:+.4f}]{'\\*' if p < 0.05 else ''}")
        out.append(f"| {lab if i == 0 else ''} | {name} | " + " | ".join(cells) + " |")
out.append("")

# Table 7: explanations
out.append("**Table 7.** Compactness and stability of SHAP explanations of the best model on each dataset (25 folds). k80: features needed for 80% of the attribution; k80/p: k80 as a share of the number of features; concepts: clinical concepts needed for 80% of the attribution; global τ: mean Kendall τ between the feature rankings of the 25 folds; local τ: mean Kendall τ between the five explanations of each of 500 patients.\n")
out.append("| Dataset (model) | Representation | Features | k80 | k80/p | Concepts | Global τ | Local τ |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
best = {"cardio": "XGBoost", "framingham": "LR", "nhanes": "LR"}
for ds, lab, rd in DS:
    c = pd.read_csv(f"results_round3/{ds}_shap_compactness_stability.csv")
    l = pd.read_csv(f"results_round3/{ds}_shap_local_stability.csv").set_index("representation")
    for i, x in enumerate(c.itertuples()):
        k = f"{x.k80_mean:.1f}" + (f" ± {x.k80_sd:.1f}" if x.k80_sd > 0.05 else "")
        out.append(f"| {lab + ' (' + best[ds] + ')' if i == 0 else ''} | {REP[x.representation].split(' ', 1)[0]} | {x.n_features} | {k} | {100 * x.k80_mean / x.n_features:.0f}% | {x.concepts80_mean:.1f} | {x.tau_25folds:.2f} | {l.loc[x.representation, 'local_tau_mean']:.2f} |")
out.append("")
import re
txt = re.sub(r"(?<![\w.])-(?=\d)", "−", "\n".join(out))
open("tables/main_tables.md", "w").write(txt)
print("\n".join(out))
