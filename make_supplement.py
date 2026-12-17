"""Builds supplement/Supplementary_Material.md for the restructured manuscript (three datasets, numbered in order of use)."""
import json, os, re
import pandas as pd

R3D, RV, EXT = "results_round3", "results_revision", "results_extension"
DSL = [("cardio", "Kaggle"), ("framingham", "Framingham"), ("nhanes", "NHANES")]
RD = {"cardio": "results_cardio", "framingham": "results_framingham", "nhanes": "results_nhanes"}
MN = {"LogReg": "LR", "DecisionTree": "DT", "RandomForest": "RF", "XGBoost": "XGB"}
BEST = {"cardio": ("XGBoost", "Kaggle (XGBoost)"), "framingham": ("LogReg", "Framingham (LR)"), "nhanes": ("LogReg", "NHANES (LR)")}


def code(s): return s.split()[0]
def comp(s): return " vs ".join(code(x) for x in s.split(" vs "))
def fp(p): return "<0.001" if p < 0.001 else f"{p:.3f}"
def ci(a, b): return f"[{a:+.4f}, {b:+.4f}]"
def mn(x): return MN.get(x, x)
def ex(p): return os.path.exists(p)


L = ["# Supplementary Material\n",
     "**Semantic feature engineering for cardiovascular disease prediction: a controlled study of representation, performance and explainability**\n",
     "Representations: R1 raw; R2 semantic only; R3 raw + semantic; R4 raw + basic semantic; R5 raw + numeric derived; R6 raw + interactions; R7 data-driven categories; R8 compact numeric (seven principal components). Models: LR, logistic regression; DT, decision tree; RF, random forest; XGB, XGBoost. Unless stated otherwise, differences are means over the 25 folds with 95% confidence intervals from the corrected resampled t-test, and p-values are Holm-adjusted.\n"]

# ---------------------------------------------------------------- S2 record flow
L.append("## Table S1. Record flow\n")
L.append("Plausibility limits are fixed in advance and applied in the order shown. For NHANES, the cohort is built from the public-use examination files of 1999–2010 linked with the 2019 public-use linked mortality files.\n")
L.append("| Dataset | Step | Removed | Remaining | Outcome rate |\n| --- | --- | --- | --- | --- |")
fl = pd.read_csv("data/nhanes_flow.csv")
for ds, lab in DSL:
    if ds == "nhanes":
        t = fl[fl.cycle != "all"].groupby("step", sort=False).remaining.sum()
        prev = None
        for step, v in t.items():
            L.append(f"| {lab if prev is None else ''} | {step.replace('40-79', '40–79')} (six cycles) | {'' if prev is None else f'{prev - v:,}'} | {v:,} | |")
            prev = v
        v = int(fl[fl.cycle == "all"].remaining.iloc[0])
        L.append(f"| | Complete on all predictors | {prev - v:,} | {v:,} | |")
    lg = pd.read_csv(f"{RD[ds]}/exp0_cleaning_log.csv")
    for i, r in enumerate(lg.itertuples()):
        if ds == "nhanes" and i == 0:
            continue
        rate = "" if pd.isna(r[4]) else f"{r[4]}%"
        L.append(f"| {lab if (i == 0 and ds != 'nhanes') else ''} | {re.sub(r'(\d)-(\d)', r'\1–\2', r.Step).replace('>=', '≥').replace('12–60', '12–60 kg/m²')} | {int(r.Removed):,} | {int(r.Remaining):,} | {rate} |")
L.append("")
L.append("NHANES participants per cycle (examined and aged 40–79 / eligible for linkage / without prior CVD): " +
         "; ".join(f"{c.replace('_', '–')}: " + " / ".join(f"{int(x):,}" for x in g.remaining)
                   for c, g in fl[fl.cycle != "all"].groupby("cycle", sort=False)) + ".\n")

# ---------------------------------------------------------------- S1 SNOMED CT
s1 = [('Blood-pressure category', '0 Normal (SBP < 120 and DBP < 80)', '2004005 | Normal blood pressure (finding)', ''), ('', '1 Elevated (SBP 120–129 and DBP < 80)', 'No guideline-specific concept; parent 392570002 | Blood pressure finding', 'Closest concept'), ('', '2 Stage 1 hypertension (SBP 130–139 or DBP 80–89)', '38341003 | Hypertensive disorder, systemic arterial (disorder)', 'Stage not encoded in the concept'), ('', '3 Stage 2 hypertension (SBP ≥ 140 or DBP ≥ 90)', '38341003 | Hypertensive disorder, systemic arterial (disorder)', 'Stage not encoded in the concept'), ('BMI category', '0 Underweight (< 18.5)', '248342006 | Underweight', ''), ('', '1 Normal (18.5 to < 25)', '35425004 | Normal body mass index', ''), ('', '2 Overweight (25 to < 30)', '238131007 | Overweight; 162863004 | Body mass index 25-29 - overweight', ''), ('', '3 Obese (≥ 30)', '414916001 | Obesity; 162864005 | Body mass index 30+ - obesity', ''), ('Metabolic risk', 'Glucose above normal / impaired (Framingham 100–125 mg/dL)', '390951007 | Impaired fasting glycemia (disorder)', ''), ('', 'Glucose well above normal / diabetic range (≥ 126 mg/dL)', '73211009 | Diabetes mellitus (disorder)', 'Single reading; not a diagnosis'), ('', 'Cholesterol above normal', '370992007 | Disorder of lipoprotein metabolism (disorder)', 'Closest verified concept'), ('Lifestyle risk', 'Smoking', '77176002 | Smoker (finding)', ''), ('', 'Moderate/heavy smoking (Framingham ≥ 20 cigarettes/day)', '230062009 | Moderate cigarette smoker', 'Closest verified concept'), ('', 'Alcohol intake', '219006 | Current drinker of alcohol', ''), ('', 'Physical inactivity', '68130003 | Physical activity (observable entity), value absent', 'Post-coordinated'), ('Age group', '< 45, 45–54, ≥ 55 years', 'No pre-coordinated concept; represented as the age observation', ''), ('CSRI', 'Continuous 0–1', 'None (study-specific index)', '')]
L.append("## Table S2. Semantic feature levels and corresponding SNOMED CT concepts\n")
L.append("Concept identifiers were taken from published SNOMED CT value sets and code lists (NHS England primary-care reference sets on OpenCodelists, HL7 FHIR value sets and the SNOMED CT browser). Levels without a single matching pre-coordinated concept are mapped to the closest concept, as noted. On the NHANES data, the glycemic levels are defined from HbA1c (5.7–6.4% and ≥ 6.5% or diagnosed diabetes) and are mapped to the same concepts as the glucose levels, and low HDL cholesterol is mapped to the closest concept for cholesterol.\n")
L.append("| Feature | Level | SNOMED CT concept | Note |\n| --- | --- | --- | --- |")
L += ["| " + " | ".join(r) + " |" for r in s1]
L.append("")

# ---------------------------------------------------------------- S3 prevalence
LEV = {"bp_cat": ("Blood-pressure category", ["Normal", "Elevated", "Stage 1", "Stage 2"]),
       "bmi_cat": ("BMI category", ["Underweight", "Normal", "Overweight", "Obese"]),
       "age_risk": ("Age group", ["< 45", "45–54", "≥ 55"])}
L.append("## Table S3. Prevalence of the concept levels and outcome rate per level\n")
L.append("Outcome: prevalent CVD (Kaggle), 10-year coronary heart disease (Framingham) and 9-year cardiovascular death (NHANES).\n")
L.append("| Feature | Level | " + " | ".join(f"{lab} % (outcome rate)" for _, lab in DSL) + " |\n| --- | --- | --- | --- | --- |")
dist = {ds: pd.read_csv(f"{RD[ds]}/table_semantic_feature_distribution.csv") for ds, _ in DSL}
feats = list(dict.fromkeys(sum([list(d.feature) for d in dist.values()], [])))
for f in feats:
    levels = sorted(set(sum([list(d[d.feature == f].level) for d in dist.values()], [])))
    for j, lv in enumerate(levels):
        name, labs = LEV.get(f, (f.replace("_", " ").capitalize(), None))
        lvl = labs[int(lv)] if labs and int(lv) < len(labs) else str(lv)
        cells = []
        for ds, _ in DSL:
            x = dist[ds][(dist[ds].feature == f) & (dist[ds].level == lv)]
            cells.append("–" if x.empty else f"{x.pct.iloc[0]:.1f} ({100 * x.cvd_rate.iloc[0]:.1f}%)")
        L.append(f"| {name if j == 0 else ''} | {lvl} | " + " | ".join(cells) + " |")
L.append("")

# ---------------------------------------------------------------- S4 hyperparameters
L.append("## Table S4. Most frequently selected hyperparameters\n")
L.append("Configuration selected most often across the 25 outer folds by the inner randomized search (search spaces in Supplementary Methods M3), with the number of folds in which it was selected; R1, R2 and R3 are shown.\n")
L.append("| Dataset | Model | Representation | Most frequent configuration | Folds |\n| --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    h = pd.read_csv(f"{RD[ds]}/exp1_best_hyperparams.csv")
    h = h[h.representation.str.match(r"R[123] ")]
    for (mo, rep), sub in h.groupby(["model", "representation"]):
        vc = sub.params.value_counts(); cfg = json.loads(vc.index[0])
        L.append(f"| {lab} | {mn(mo)} | {code(rep)} | " + ", ".join(f"{k.replace('clf__', '')}={v}" for k, v in sorted(cfg.items())) + f" | {vc.iloc[0]}/25 |")
L.append("")

# ---------------------------------------------------------------- Supplementary Methods
sm = open("docs/supplementary_methods.md").read()
sm = sm.replace("Supplementary Table S22", "Supplementary Table S1").replace("Supplementary Table S21", "Supplementary Table S1").replace("Supplementary Table S20", "Supplementary Table S16")
L.append(sm.strip() + "\n")

# ---------------------------------------------------------------- S5 all metrics
L.append("## Table S5. All metrics of the eight representations (mean ± SD over 25 folds)\n")
mets = ["ROC_AUC", "PR_AUC", "F1", "Accuracy", "Recall", "Specificity", "Brier"]
L.append("| Dataset | Model | Representation | " + " | ".join(m.replace("_", "-") for m in mets) + " |\n| --- | --- | --- | " + " | ".join("---" for _ in mets) + " |")
for ds, lab in DSL:
    a = pd.read_csv(f"{RD[ds]}/exp1_fold_results.csv"); b = pd.read_csv(f"{R3D}/{ds}_r7r8_folds.csv")
    r = pd.concat([a, b[a.columns.intersection(b.columns)]], ignore_index=True)
    for (mo, rep), sub in r.groupby(["model", "representation"]):
        L.append(f"| {lab} | {mn(mo)} | {code(rep)} | " + " | ".join(f"{sub[m].mean():.3f} ± {sub[m].std():.3f}" if m in sub else "–" for m in mets) + " |")
L.append("")

# ---------------------------------------------------------------- S6 pairwise comparisons
L.append("## Table S6. Pairwise comparisons of R2 to R6 with R1\n")
L.append("Mean difference (first minus second representation); Holm adjustment within each metric and dataset; Wilcoxon p unadjusted; wins: folds (of 25) in which the first representation scored higher. For the Brier score, negative differences favor the first representation.\n")
L.append("| Dataset | Metric | Model | Comparison | Difference [95% CI] | p (Holm) | p (Wilcoxon) | Wins |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    s = pd.read_csv(f"{RD[ds]}/exp2_statistical_tests.csv")
    s = s[s.metric.isin(["ROC_AUC", "PR_AUC", "Brier"])]
    for _, x in s.iterrows():
        L.append(f"| {lab} | {x.metric.replace('_', '-')} | {mn(x.model)} | {comp(x.comparison)} | {x.mean_diff:+.4f} {ci(x.ci95_low, x.ci95_high)} | {fp(x.p_holm)} | {fp(x.p_wilcoxon)} | {int(x.wins)}/{int(x.folds)} |")
L.append("")

# ---------------------------------------------------------------- S7 equivalence
L.append("## Table S7. Equivalence tests with three margins (ROC-AUC)\n")
L.append("Two one-sided tests; equivalence is concluded when the Holm-adjusted p-value is below 0.05, that is, when the 90% corrected confidence interval lies inside the margin. Holm adjustment within each dataset and margin.\n")
L.append("| Dataset | Comparison | Model | Difference [90% CI] | ±0.0025 | ±0.005 | ±0.01 |\n| --- | --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    e = pd.read_csv(f"{R3D}/{ds}_equivalence_margins.csv")
    for (c, m_), g in e.groupby(["comparison", "model"], sort=False):
        g = g.set_index("margin"); x = g.iloc[0]
        yn = lambda mg: ("Yes" if g.loc[mg, "equivalent_holm"] else "No") + f" ({fp(g.loc[mg, 'p_tost_holm'])})"
        L.append(f"| {lab} | {c} | {mn(m_)} | {x['diff']:+.4f} [{x.ci90_lo:+.4f}, {x.ci90_hi:+.4f}] | {yn(0.0025)} | {yn(0.005)} | {yn(0.01)} |")
L.append("")

# ---------------------------------------------------------------- S8 calibration
L.append("## Table S8. Calibration\n")
L.append("Upper part: calibration slope (ideal 1) and intercept (ideal 0), mean ± SD over 25 folds. Lower part: Murphy decomposition of the Brier score of the out-of-fold predictions (ten equal-width bins, mean over the five repeats); Brier ≈ reliability − resolution + uncertainty, where lower reliability and higher resolution are better. The decomposition is not reported for NHANES, as almost all predictions fall in the first bin at a prevalence of 2.2%.\n")
L.append("| Dataset | Model | Representation | Slope | Intercept |\n| --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    p = f"{RV}/{ds}_calibration_summary.csv"
    if not ex(p): continue
    for _, x in pd.read_csv(p).iterrows():
        L.append(f"| {lab} | {mn(x.model)} | {code(x.representation)} | {x.slope_mean:.3f} ± {x.slope_sd:.3f} | {x.intercept_mean:+.3f} ± {x.intercept_sd:.3f} |")
L.append("")
L.append("| Dataset | Model | Representation | Brier | Reliability | Resolution | Uncertainty |\n| --- | --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL[:2]:
    for _, x in pd.read_csv(f"{R3D}/{ds}_brier_decomposition.csv").iterrows():
        L.append(f"| {lab} | {mn(x.model)} | {code(x.representation)} | {x.brier:.4f} | {x.reliability:.4f} | {x.resolution:.4f} | {x.uncertainty:.4f} |")
L.append("")
L.append("![**Fig. S1.** Calibration curves by decile of predicted risk (out-of-fold predictions, mean over the five repeats) for the best model on each dataset.](figures/FigureS1_calibration.png){width=100%}\n")

# ---------------------------------------------------------------- S9 R7/R8
L.append("## Table S9. Comparisons of the data-driven categories (R7) and the principal components (R8) with R1 and R2 (ROC-AUC)\n")
L.append("| Dataset | Model | Comparison | Difference [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    for _, x in pd.read_csv(f"{R3D}/{ds}_r7r8_tests_ROC_AUC.csv").iterrows():
        L.append(f"| {lab} | {mn(x.model)} | {comp(x.comparison)} | {x['diff']:+.4f} {ci(x.ci_lo, x.ci_hi)} | {fp(x.p_holm)} |")
L.append("")
for ds, lab in DSL:
    c = pd.read_csv(f"{R3D}/{ds}_r7_cutpoints_fold0.csv")
    L.append(f"R7 cut-points on the first training fold, {lab}: " + "; ".join(f"{v}: {k}" for v, k in zip(c.variable, c.cuts)) + ".\n")

# ---------------------------------------------------------------- S10 spline
L.append("## Table S10. Spline logistic regression on the raw attributes (ROC-AUC)\n")
L.append("Each continuous raw attribute is expanded into a cubic spline basis with five knots at quantiles of the training fold; binary attributes enter linearly.\n")
L.append("| Dataset | Comparison | AUC (spline) | AUC (reference) | Difference [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    for _, x in pd.read_csv(f"{R3D}/{ds}_gam_tests.csv").iterrows():
        L.append(f"| {lab} | {x.comparison.replace('R1 Spline LR', 'Spline LR').replace('R2 Semantic', 'LR R2').replace('R1 Raw', 'LR R1')} | {x.mean_a:.3f} | {x.mean_b:.3f} | {x['diff']:+.4f} {ci(x.ci_lo, x.ci_hi)} | {fp(x.p_holm)} |")
L.append("")

# ---------------------------------------------------------------- S11 encoding
L.append("## Table S11. One-hot versus ordinal encoding of the semantic categories (logistic regression, ROC-AUC)\n")
L.append("The categories are one-hot encoded and the CSRI is kept continuous.\n")
L.append("| Dataset | Representation | One-hot | Ordinal | One-hot − ordinal [95% CI] | One-hot − R1 [95% CI] |\n| --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    p = f"{RV}/{ds}_encoding_summary.csv"
    if not ex(p): continue
    e = pd.read_csv(p); e = e[e.metric == "ROC_AUC"]
    for rep, g in e.groupby("representation", sort=False):
        o = g[g.comparison == "vs ordinal"].iloc[0]; r = g[g.comparison == "vs R1 Raw"].iloc[0]
        L.append(f"| {lab} | {rep.split(' (')[0]} | {o.onehot_mean:.4f} | {o.ref_mean:.4f} | {o.mean_diff:+.4f} {ci(o.ci95_low, o.ci95_high)} | {r.mean_diff:+.4f} {ci(r.ci95_low, r.ci95_high)} |")
L.append("")

# ---------------------------------------------------------------- S14 subgroups
L.append("## Table S12. Discrimination and calibration slope by sex and age band (out-of-fold predictions, mean over the five repeats)\n")
L.append("| Dataset | Model | Subgroup | n (events) | AUC R1 | AUC R2 | AUC R3 | Slope R1 / R2 / R3 |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    s_ = pd.read_csv(f"{R3D}/{ds}_subgroups_summary.csv")
    for (m_, sg), g in s_.groupby(["model", "subgroup"]):
        g = g.set_index("representation"); r1, r2, r3 = (g.loc[r] for r in ["R1 Raw", "R2 Semantic", "R3 Raw+Semantic"])
        L.append(f"| {lab} | {mn(m_)} | {sg} | {int(r1.n):,} ({int(r1.events):,}) | {r1.auc:.3f} | {r2.auc:.3f} | {r3.auc:.3f} | {r1.slope:.2f} / {r2.slope:.2f} / {r3.slope:.2f} |")
L.append("")

# ---------------------------------------------------------------- S12 ablations
L.append("## Table S13. Ablations (ROC-AUC)\n")
L.append("Upper part: removal of each semantic group from R3 (difference = full − ablated; a positive value means that the model is worse without the group). Middle part: variants of R2, namely without the CSRI, without the three aggregate features, and with the metabolic and lifestyle scores and the CSRI replaced by the individual risk factors. Lower part: post hoc replacement of the age group of R2 by the continuous age.\n")
L.append("| Dataset | Model | Removed group | Difference [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    a = pd.read_csv(f"{RD[ds]}/exp3_ablation_summary.csv"); a = a[a.metric == "ROC_AUC"]
    for _, x in a.iterrows():
        L.append(f"| {lab} | {mn(x.model)} | {x.removed} | {x.delta:+.4f} {ci(x.ci95_low, x.ci95_high)} | {fp(x.p_holm)} |")
L.append("")
L.append("| Dataset | Model | Variant | AUC | Difference vs R2 [95% CI] | p (Holm) | Difference vs R1 [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    t = pd.read_csv(f"{R3D}/{ds}_abl2_tests.csv"); t["variant"] = t.comparison.str.split(" vs ").str[0]
    for (m_, v), g in t.groupby(["model", "variant"], sort=False):
        a = g[g.comparison.str.endswith("R2 Semantic")].iloc[0]; b = g[g.comparison.str.endswith("R1 Raw")].iloc[0]
        L.append(f"| {lab} | {mn(m_)} | {v} | {a.mean_a:.3f} | {a['diff']:+.4f} {ci(a.ci_lo, a.ci_hi)} | {fp(a.p_holm)} | {b['diff']:+.4f} {ci(b.ci_lo, b.ci_hi)} | {fp(b.p_holm)} |")
L.append("")
L.append("| Dataset | Model | Comparison | AUC | Reference | Difference [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    for _, x in pd.read_csv(f"{R3D}/{ds}_agecheck_tests.csv").iterrows():
        L.append(f"| {lab} | {mn(x.model)} | {x.comparison.replace('R2 with continuous age', 'R2 (continuous age)').replace('R2 Semantic', 'R2').replace('R1 Raw', 'R1')} | {x.mean_a:.3f} | {x.mean_b:.3f} | {x['diff']:+.4f} {ci(x.ci_lo, x.ci_hi)} | {fp(x.p_holm)} |")
L.append("")

# ---------------------------------------------------------------- S13 learning curve
L.append("## Table S14. Learning curve on the Kaggle data (ROC-AUC, mean ± SD over 25 folds)\n")
sm_ = pd.read_csv("results_learning_curve/lc_summary.csv")
reps = ["R1 Raw", "R2 Semantic", "R3 Raw+Semantic"]
L.append("| Model | Training records | R1 | R2 | R3 |\n| --- | --- | --- | --- | --- |")
for (mo, fr), sub in sm_.groupby(["model", "fraction"]):
    sub = sub.set_index("representation")
    L.append(f"| {mn(mo)} | {int(sub.n_train.iloc[0]):,} ({fr:.0%}) | " + " | ".join(f"{sub.loc[r, 'auc_mean']:.3f} ± {sub.loc[r, 'auc_sd']:.3f}" for r in reps) + " |")
L.append("")

# ---------------------------------------------------------------- S15 SHAP
L.append("## Table S15. SHAP explanations: full compactness and stability measures and share of attribution by concept\n")
L.append("k80/p: features needed for 80% of the attribution relative to the number of features; top-1 and top-3: agreement on the most important feature and overlap of the three most important features across the five explanations of the same patient. Shares are means ± SD over the 25 folds (%).\n")
L.append("| Dataset (model) | Representation | Features | k80 | k80/p | Concepts for 80% | Global τ | Local τ | Top-1 agreement | Top-3 overlap |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for ds, _ in DSL:
    c = pd.read_csv(f"{R3D}/{ds}_shap_compactness_stability.csv"); l = pd.read_csv(f"{R3D}/{ds}_shap_local_stability.csv").set_index("representation")
    for _, x in c.iterrows():
        y = l.loc[x.representation]
        L.append(f"| {BEST[ds][1]} | {code(x.representation)} | {x.n_features} | {x.k80_mean:.2f} ± {x.k80_sd:.2f} | {x.k80_over_p:.2f} | {x.concepts80_mean:.2f} | {x.tau_25folds:.2f} | {y.local_tau_mean:.2f} | {y.top1_agreement:.2f} | {y.top3_overlap:.2f} |")
L.append("")
L.append("| Dataset | Concept | R1 | R2 | R3 |\n| --- | --- | --- | --- | --- |")
for ds, lab in DSL:
    c = pd.read_csv(f"{R3D}/{ds}_shap_concept_shares.csv")
    for con, g in c.groupby("concept"):
        g = g.set_index("representation")
        cell = lambda r: f"{100 * g.loc[r, 'mean']:.1f} ± {100 * g.loc[r, 'std']:.1f}" if r in g.index else "–"
        L.append(f"| {lab} | {con} | {cell('R1 Raw')} | {cell('R2 Semantic')} | {cell('R3 Raw+Semantic')} |")
L.append("")

# ---------------------------------------------------------------- S16 point score and PCE
L.append("## Table S16. Concept-based integer point score and pooled cohort equations (ROC-AUC)\n")
L.append("Upper part: performance over 25 folds (construction in Supplementary Methods M6 and M7). Lower part: points of a score fitted on all records, shown for illustration only and not intended for clinical use.\n")
L.append("| Dataset | Comparison | AUC | AUC (reference) | Difference [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- | --- |")
rn = lambda s: s.replace("Point score (concepts)", "Point score").replace("R1 Spline LR", "spline LR").replace("R2 Semantic", "LR R2").replace("R1 Raw", "LR R1").replace("PCE (recalibrated)", "PCE (recalibrated)")
for ds, lab in DSL:
    for f in [f"{R3D}/{ds}_points_tests.csv", f"{R3D}/{ds}_pce_tests.csv"]:
        if ex(f):
            for _, x in pd.read_csv(f).iterrows():
                L.append(f"| {lab} | {rn(x.comparison)} | {x.mean_a:.3f} | {x.mean_b:.3f} | {x['diff']:+.4f} {ci(x.ci_lo, x.ci_hi)} | {fp(x.p_holm)} |")
L.append("")
pts = {ds: pd.read_csv(f"{R3D}/{ds}_points_table.csv").set_index("item").points for ds, _ in DSL}
L.append("| Item | " + " | ".join(f"{lab} points" for _, lab in DSL) + " |\n| --- | --- | --- | --- |")
for it in list(dict.fromkeys(sum([list(p.index) for p in pts.values()], []))):
    L.append(f"| {it} | " + " | ".join(f"{int(pts[ds][it]):+d}" if it in pts[ds].index else "–" for ds, _ in DSL) + " |")
L.append("\nReference levels: female sex, normal blood pressure, normal BMI, age < 45 years, normal cholesterol and glycemia, non-smoker and, on the Kaggle data, no alcohol intake and physically active.\n")

# ---------------------------------------------------------------- S17 transport
if ex(f"{EXT}/transport.csv"):
    L.append("## Table S17. Transportability: external and internal ROC-AUC of every source–target pair\n")
    L.append("External AUC: model trained on the full source dataset and evaluated on the full target dataset. Internal AUC: 5-fold cross-validation within the target dataset with the same features. Transport loss = internal − external. Feature sets in Supplementary Methods M8.\n")
    L.append("| Source → target | Model | Set | Features | External AUC | Internal AUC | Transport loss |\n| --- | --- | --- | --- | --- | --- | --- |")
    for _, x in pd.read_csv(f"{EXT}/transport.csv").iterrows():
        L.append(f"| {x.source} → {x.target} | {mn(x.model)} | {x.representation} | {x.features} | {x.external_auc:.3f} | {x.internal_auc_target:.3f} | {x.transport_loss:+.3f} |")
    L.append("")
    L.append("| Source → target | Model | Comparison | Difference in external AUC [95% bootstrap CI] | Difference in transport loss |\n| --- | --- | --- | --- | --- |")
    for _, x in pd.read_csv(f"{EXT}/transport_comparisons.csv").iterrows():
        L.append(f"| {x.source} → {x.target} | {mn(x.model)} | {x.comparison} | {x.external_diff:+.4f} {ci(x.ci_lo, x.ci_hi)} | {x.transport_loss_diff:+.4f} |")
    L.append("")

# ---------------------------------------------------------------- S18 noise
L.append("## Table S18. Loss of ROC-AUC under measurement error in the test data\n")
L.append("Gaussian error at three levels is added to the continuous variables of the validation folds and the semantic features are recomputed from the noisy values (Supplementary Methods M10). Loss = clean AUC − noisy AUC, mean over folds and draws; the comparison gives the difference between the losses of R2 and R1 with its 95% interval (a negative value means that R2 loses less).\n")
L.append("| Dataset | Model | Level | Loss R1 | Loss R2 | Loss R3 | R2 − R1 [95% CI] |\n| --- | --- | --- | --- | --- | --- | --- |")
ns = pd.read_csv(f"{EXT}/noise_summary.csv"); nc = pd.read_csv(f"{EXT}/noise_comparisons.csv")
order = {"low": 0, "moderate": 1, "high": 2}
for (d, m_, lv), g in sorted(ns.groupby(["dataset", "model", "level"]), key=lambda k: (["Kaggle", "Framingham", "NHANES"].index(k[0][0]), k[0][1], order[k[0][2]])):
    g = g.set_index("representation")
    c = nc[(nc.dataset == d) & (nc.model == m_) & (nc.level == lv) & nc.comparison.str.startswith("R2")].iloc[0]
    lo = lambda r: f"{g.loc[r, 'loss']:.4f}" if r in g.index else "–"
    L.append(f"| {d} | {mn(m_)} | {lv} | {lo('R1 Raw')} | {lo('R2 Semantic')} | {lo('R3 Raw+Semantic')} | {c['diff']:+.4f} {ci(c.lo, c.hi)} |")
L.append("")

# ---------------------------------------------------------------- S19 other robustness
L.append("## Table S19. Other robustness checks (ROC-AUC)\n")
L.append("Upper part: Framingham data with R2 plus the raw variables that no concept summarizes (blood-pressure medication, diabetes, prevalent hypertension, prevalent stroke and heart rate; R2+). Middle part: Framingham data with median and mode imputation fitted inside each training fold instead of the complete-case analysis. Lower part: XGBoost on the Kaggle data with a larger tuning budget (24 configurations and an inner subsample of 30,000 records, five folds of the first repeat).\n")
L.append("| Analysis | Model | Comparison | AUC | Reference | Difference [95% CI] | p (Holm) |\n| --- | --- | --- | --- | --- | --- | --- |")
s = pd.read_csv(f"{RV}/framingham_r2plus_summary.csv"); s = s[s.metric == "ROC_AUC"]
for _, x in s.iterrows():
    L.append(f"| R2+ | {mn(x.model)} | {x.comparison} | {x.r2plus_mean:.4f} | {x.ref_mean:.4f} | {x.mean_diff:+.4f} {ci(x.ci95_low, x.ci95_high)} | {fp(x.p_holm)} |")
s = pd.read_csv(f"{RV}/framingham_impute_summary.csv")
for _, x in s.iterrows():
    L.append(f"| Imputation (n = {int(x.n):,}) | {mn(x.model)} | {x.comparison} | {x.auc_x:.4f} | {x.auc_r1:.4f} | {x.mean_diff:+.4f} {ci(x.ci95_low, x.ci95_high)} | {fp(x.p_holm)} |")
L.append("")
L.append("| Quantity (Kaggle, XGBoost) | Standard budget | Larger budget | Change |\n| --- | --- | --- | --- |")
t = pd.read_csv(f"{R3D}/cardio_tuning_summary.csv")
for _, x in t.iterrows():
    if pd.notna(x.get("auc_standard")):
        L.append(f"| AUC {code(x.representation)} | {x.auc_standard:.4f} | {x.auc_large:.4f} | {x.gain:+.4f} |")
st = t.set_index("representation")["gain"]
for r in ["R2", "R3"]:
    L.append(f"| {r} − R1 | {st[f'{r} - R1 (standard)']:+.4f} | {st[f'{r} - R1 (large)']:+.4f} | |")
L.append("")
L.append("![**Fig. S2.** Exploratory decision curve analysis on the Framingham data (logistic regression, out-of-fold predictions, mean net benefit over the five repeats).](figures/FigureS2_decision_curve.png){width=90%}\n")

txt = re.sub(r"(?<![\w.])-(?=\d)", "−", "\n".join(L))
open("supplement/Supplementary_Material.md", "w").write(txt)
print("ok", len(L), "lines;", len(re.findall(r"^## Table S", txt, re.M)), "tables")
