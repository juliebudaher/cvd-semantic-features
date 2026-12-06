"""Post hoc check: R2 with continuous age instead of the age group (logistic regression and XGBoost)."""
import sys, pandas as pd
import round3_experiments as r
for ds in sys.argv[1:]:
    r.DS = ds
    df, y, folds, rd = r.load(ds)
    cols = ["gender", "bp_cat", "bmi_cat", "age", "metabolic_risk", "lifestyle_risk", "csri"]
    res = r.run_custom(df, y, folds, "agecheck", {"R2 with continuous age": (cols, r.std_builder)}, ["LogReg", "XGBoost"])
    out = r.compare(res, rd, folds, [("R2 with continuous age", "R2 Semantic"), ("R2 with continuous age", "R1 Raw")], "agecheck_tests")
    print(ds); print(out[["model", "comparison", "mean_a", "mean_b", "diff", "ci_lo", "ci_hi", "p_holm"]].round(4).to_string())
