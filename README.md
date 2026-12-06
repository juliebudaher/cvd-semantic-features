# Semantic feature engineering for cardiovascular disease prediction

Code and results for the paper:

> Bu Daher J. *Semantic feature engineering for cardiovascular disease prediction: a controlled study of representation, performance and explainability.* Submitted to *Computers in Biology and Medicine*, 2026.

The study tests whether guideline-defined clinical concepts (blood-pressure stage, BMI class, age group, metabolic and lifestyle risk, and a composite index) change the performance or the explanations of CVD prediction models. Eight input representations, including size-matched controls without clinical knowledge, are compared with four learners on three datasets (Kaggle CVD, 68,557 records; Framingham, 3,750; NHANES 1999–2010 with linked mortality, 13,194), using 5 × 5 repeated stratified cross-validation, nested tuning, corrected resampled t-tests, equivalence tests and SHAP.

## Contents

| Path | What it is |
| --- | --- |
| `cvd_semantic_experiments.py` | Main pipeline: cleaning, semantic features, representations R1–R6, tuning, cross-validation, statistics, ablation |
| `round3_experiments.py` | R7 (data-driven categories) and R8 (PCA), out-of-fold predictions and SHAP over 25 folds, calibration, subgroups, decision curves, spline model, R2 ablations, tuning budget, point score, pooled cohort equations |
| `extension_experiments.py` | Pre-specified analyses H5–H7: transfer between datasets, record uniqueness, measurement error |
| `revision_experiments.py` | Equivalence, one-hot encoding, Framingham R2+ and imputation, calibration slope, patient explanations |
| `learning_curve.py` | Learning curve on the Kaggle data (1% to 100% of each training fold) |
| `age_check.py` | Post hoc check: R2 with continuous age |
| `nhanes_prepare.py`, `download_nhanes.py` | Download the NHANES files and build the cohort |
| `pce.py` | ACC/AHA pooled cohort equations (Goff et al., 2014) |
| `make_figures.py`, `make_round3_figures.py` | Figures 1–3 and Supplementary Figures S1–S2 |
| `make_main_tables.py`, `make_supplement.py` | Main result tables and Supplementary Tables S1–S19, generated from the result files |
| `docs/supplementary_methods.md` | Supplementary Methods M1–M10 |
| `results_*/` | All fold-level results, statistical tests, ablations and SHAP outputs |
| `figures/` | Paper figures |
| `data/` | Data instructions (see `data/README.md`) and the derived NHANES cohort |

## How to reproduce

```bash
pip install -r requirements.txt
# Kaggle files: see data/README.md
python download_nhanes.py && python nhanes_prepare.py

# Main experiment (R1-R6) on each dataset
python cvd_semantic_experiments.py --data data/cardio_train.csv --dataset cardio --out results_cardio
python cvd_semantic_experiments.py --data data/framingham.csv --dataset framingham --out results_framingham
python cvd_semantic_experiments.py --data data/nhanes_cohort.csv --dataset nhanes --out results_nhanes

# Controls, SHAP and additional analyses
for d in cardio framingham nhanes; do
  python round3_experiments.py --dataset $d --parts r7r8 oof margins calib subgroups gam abl2 points
  python revision_experiments.py --dataset $d --parts equiv encoding calib
done
python round3_experiments.py --dataset framingham --parts dca
python round3_experiments.py --dataset nhanes --parts dca      # computed but not reported (2.2% prevalence)
python round3_experiments.py --dataset cardio --parts tuning
python round3_experiments.py --dataset nhanes --parts pce
python revision_experiments.py --dataset framingham --parts r2plus impute
python revision_experiments.py --dataset cardio --parts patients
python learning_curve.py
python age_check.py cardio framingham nhanes
python extension_experiments.py --parts privacy noise transport

# Figures and tables
python make_figures.py 1 2 3 && python make_round3_figures.py
python make_main_tables.py && python make_supplement.py
```

Every run uses random seed 42. The main Kaggle run and the SHAP analysis take several hours on a laptop CPU.

## Citation

If you use this code, please cite the paper above. The citation will be updated after publication.

## License

MIT License (see `LICENSE`). The datasets keep their own licenses and terms of use.
