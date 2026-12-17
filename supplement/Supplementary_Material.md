# Supplementary Material

**Semantic feature engineering for cardiovascular disease prediction: a controlled study of representation, performance and explainability**

Representations: R1 raw; R2 semantic only; R3 raw + semantic; R4 raw + basic semantic; R5 raw + numeric derived; R6 raw + interactions; R7 data-driven categories; R8 compact numeric (seven principal components). Models: LR, logistic regression; DT, decision tree; RF, random forest; XGB, XGBoost. Unless stated otherwise, differences are means over the 25 folds with 95% confidence intervals from the corrected resampled t-test, and p-values are Holm-adjusted.

## Table S1. Record flow

Plausibility limits are fixed in advance and applied in the order shown. For NHANES, the cohort is built from the public-use examination files of 1999–2010 linked with the 2019 public-use linked mortality files.

| Dataset | Step | Removed | Remaining | Outcome rate |
| --- | --- | --- | --- | --- |
| Kaggle | Initial records | 0 | 70,000 |  |
|  | Duplicate rows removed | 24 | 69,976 |  |
|  | Systolic outside 80–250 mmHg | 247 | 69,729 |  |
|  | Diastolic outside 40–150 mmHg | 1,015 | 68,714 |  |
|  | Diastolic ≥ systolic | 76 | 68,638 |  |
|  | Height outside 120–220 cm | 50 | 68,588 |  |
|  | Weight outside 30–200 kg | 6 | 68,582 |  |
|  | BMI outside 12–60 kg/m² | 25 | 68,557 | 49.48% |
| Framingham | Initial records | 0 | 4,240 |  |
|  | Incomplete records (complete-case analysis) | 489 | 3,751 |  |
|  | Duplicate rows removed | 0 | 3,751 |  |
|  | Systolic outside 80–250 mmHg | 1 | 3,750 |  |
|  | Diastolic outside 40–150 mmHg | 0 | 3,750 |  |
|  | Diastolic ≥ systolic | 0 | 3,750 |  |
|  | BMI outside 12–60 kg/m² | 0 | 3,750 | 15.23% |
| NHANES | Examined, aged 40–79 (six cycles) |  | 17,652 | |
|  | Eligible for mortality linkage (six cycles) | 23 | 17,629 | |
|  | No self-reported prior CVD (six cycles) | 2,542 | 15,087 | |
| | Complete on all predictors | 1,793 | 13,294 | |
|  | Systolic outside 80–250 mmHg | 3 | 13,291 |  |
|  | Diastolic outside 40–150 mmHg | 83 | 13,208 |  |
|  | Diastolic ≥ systolic | 0 | 13,208 |  |
|  | BMI outside 12–60 kg/m² | 14 | 13,194 | 2.2% |

NHANES participants per cycle (examined and aged 40–79 / eligible for linkage / without prior CVD): 1999–2000: 2,553 / 2,550 / 2,179; 2001–2002: 2,782 / 2,779 / 2,408; 2003–2004: 2,637 / 2,630 / 2,187; 2005–2006: 2,576 / 2,576 / 2,198; 2007–2008: 3,474 / 3,473 / 2,965; 2009–2010: 3,630 / 3,621 / 3,150.

## Table S2. Semantic feature levels and corresponding SNOMED CT concepts

Concept identifiers were taken from published SNOMED CT value sets and code lists (NHS England primary-care reference sets on OpenCodelists, HL7 FHIR value sets and the SNOMED CT browser). Levels without a single matching pre-coordinated concept are mapped to the closest concept, as noted. On the NHANES data, the glycemic levels are defined from HbA1c (5.7–6.4% and ≥ 6.5% or diagnosed diabetes) and are mapped to the same concepts as the glucose levels, and low HDL cholesterol is mapped to the closest concept for cholesterol.

| Feature | Level | SNOMED CT concept | Note |
| --- | --- | --- | --- |
| Blood-pressure category | 0 Normal (SBP < 120 and DBP < 80) | 2004005 | Normal blood pressure (finding) |  |
|  | 1 Elevated (SBP 120–129 and DBP < 80) | No guideline-specific concept; parent 392570002 | Blood pressure finding | Closest concept |
|  | 2 Stage 1 hypertension (SBP 130–139 or DBP 80–89) | 38341003 | Hypertensive disorder, systemic arterial (disorder) | Stage not encoded in the concept |
|  | 3 Stage 2 hypertension (SBP ≥ 140 or DBP ≥ 90) | 38341003 | Hypertensive disorder, systemic arterial (disorder) | Stage not encoded in the concept |
| BMI category | 0 Underweight (< 18.5) | 248342006 | Underweight |  |
|  | 1 Normal (18.5 to < 25) | 35425004 | Normal body mass index |  |
|  | 2 Overweight (25 to < 30) | 238131007 | Overweight; 162863004 | Body mass index 25-29 - overweight |  |
|  | 3 Obese (≥ 30) | 414916001 | Obesity; 162864005 | Body mass index 30+ - obesity |  |
| Metabolic risk | Glucose above normal / impaired (Framingham 100–125 mg/dL) | 390951007 | Impaired fasting glycemia (disorder) |  |
|  | Glucose well above normal / diabetic range (≥ 126 mg/dL) | 73211009 | Diabetes mellitus (disorder) | Single reading; not a diagnosis |
|  | Cholesterol above normal | 370992007 | Disorder of lipoprotein metabolism (disorder) | Closest verified concept |
| Lifestyle risk | Smoking | 77176002 | Smoker (finding) |  |
|  | Moderate/heavy smoking (Framingham ≥ 20 cigarettes/day) | 230062009 | Moderate cigarette smoker | Closest verified concept |
|  | Alcohol intake | 219006 | Current drinker of alcohol |  |
|  | Physical inactivity | 68130003 | Physical activity (observable entity), value absent | Post-coordinated |
| Age group | < 45, 45–54, ≥ 55 years | No pre-coordinated concept; represented as the age observation |  |
| CSRI | Continuous 0–1 | None (study-specific index) |  |

## Table S3. Prevalence of the concept levels and outcome rate per level

Outcome: prevalent CVD (Kaggle), 10-year coronary heart disease (Framingham) and 9-year cardiovascular death (NHANES).

| Feature | Level | Kaggle % (outcome rate) | Framingham % (outcome rate) | NHANES % (outcome rate) |
| --- | --- | --- | --- | --- |
| Blood-pressure category | Normal | 13.9 (22.1%) | 24.5 (8.5%) | 33.1 (1.1%) |
|  | Elevated | 4.5 (32.3%) | 9.4 (13.6%) | 16.6 (1.7%) |
|  | Stage 1 | 47.3 (38.5%) | 30.4 (11.7%) | 24.5 (2.0%) |
|  | Stage 2 | 34.3 (78.0%) | 35.7 (23.3%) | 25.8 (4.1%) |
| BMI category | Underweight | 0.9 (27.0%) | 1.3 (14.0%) | 1.2 (2.5%) |
|  | Normal | 37.1 (39.8%) | 44.1 (12.0%) | 24.5 (2.1%) |
|  | Overweight | 35.9 (50.6%) | 41.9 (17.2%) | 37.4 (2.2%) |
|  | Obese | 26.1 (62.5%) | 12.6 (20.1%) | 36.8 (2.2%) |
| Age group | < 45 | 14.7 (29.3%) | 33.6 (6.3%) | 17.0 (0.6%) |
|  | 45–54 | 40.7 (44.7%) | 35.4 (14.7%) | 31.0 (0.8%) |
|  | ≥ 55 | 44.6 (60.5%) | 31.0 (25.5%) | 52.0 (3.5%) |
| Metabolic risk | 0 | 69.7 (43.0%) | 18.0 (10.4%) | 18.3 (1.8%) |
|  | 1 | 12.8 (58.2%) | 33.5 (13.4%) | 31.4 (1.8%) |
|  | 2 | 11.4 (68.3%) | 43.2 (16.7%) | 28.6 (2.3%) |
|  | 3 | 1.3 (72.2%) | 4.1 (25.0%) | 15.8 (2.7%) |
|  | 4 | 4.9 (68.8%) | 1.2 (51.1%) | 4.8 (3.6%) |
|  | 5 | – | – | 1.2 (5.2%) |
| Lifestyle risk | 0 | 70.7 (48.8%) | 51.1 (14.4%) | 80.0 (1.9%) |
|  | 1 | 25.2 (51.7%) | 20.2 (13.3%) | 11.5 (3.2%) |
|  | 2 | 3.7 (46.8%) | 28.6 (18.0%) | 8.5 (3.5%) |
|  | 3 | 0.4 (54.9%) | – | – |

## Table S4. Most frequently selected hyperparameters

Configuration selected most often across the 25 outer folds by the inner randomized search (search spaces in Supplementary Methods M3), with the number of folds in which it was selected; R1, R2 and R3 are shown.

| Dataset | Model | Representation | Most frequent configuration | Folds |
| --- | --- | --- | --- | --- |
| Kaggle | DT | R1 | max_depth=6, min_samples_leaf=50 | 14/25 |
| Kaggle | DT | R2 | max_depth=10, min_samples_leaf=200 | 16/25 |
| Kaggle | DT | R3 | max_depth=10, min_samples_leaf=200 | 17/25 |
| Kaggle | LR | R1 | C=10 | 14/25 |
| Kaggle | LR | R2 | C=1 | 11/25 |
| Kaggle | LR | R3 | C=1 | 19/25 |
| Kaggle | RF | R1 | max_depth=10, max_features=sqrt, min_samples_leaf=10 | 18/25 |
| Kaggle | RF | R2 | max_depth=10, max_features=0.5, min_samples_leaf=50 | 25/25 |
| Kaggle | RF | R3 | max_depth=10, max_features=0.5, min_samples_leaf=50 | 11/25 |
| Kaggle | XGB | R1 | colsample_bytree=0.85, learning_rate=0.03, max_depth=3, min_child_weight=1, subsample=0.7 | 16/25 |
| Kaggle | XGB | R2 | colsample_bytree=0.85, learning_rate=0.03, max_depth=3, min_child_weight=1, subsample=0.7 | 13/25 |
| Kaggle | XGB | R3 | colsample_bytree=0.85, learning_rate=0.03, max_depth=3, min_child_weight=1, subsample=0.7 | 13/25 |
| Framingham | DT | R1 | max_depth=10, min_samples_leaf=200 | 13/25 |
| Framingham | DT | R2 | max_depth=6, min_samples_leaf=50 | 12/25 |
| Framingham | DT | R3 | max_depth=10, min_samples_leaf=200 | 13/25 |
| Framingham | LR | R1 | C=0.01 | 14/25 |
| Framingham | LR | R2 | C=0.1 | 17/25 |
| Framingham | LR | R3 | C=0.01 | 19/25 |
| Framingham | RF | R1 | max_depth=10, max_features=sqrt, min_samples_leaf=10 | 11/25 |
| Framingham | RF | R2 | max_depth=10, max_features=0.5, min_samples_leaf=50 | 16/25 |
| Framingham | RF | R3 | max_depth=12, max_features=sqrt, min_samples_leaf=10 | 9/25 |
| Framingham | XGB | R1 | colsample_bytree=1.0, learning_rate=0.03, max_depth=3, min_child_weight=5, subsample=0.7 | 13/25 |
| Framingham | XGB | R2 | colsample_bytree=0.85, learning_rate=0.03, max_depth=3, min_child_weight=1, subsample=0.7 | 12/25 |
| Framingham | XGB | R3 | colsample_bytree=1.0, learning_rate=0.03, max_depth=3, min_child_weight=5, subsample=0.7 | 14/25 |
| NHANES | DT | R1 | max_depth=4, min_samples_leaf=200 | 10/25 |
| NHANES | DT | R2 | max_depth=4, min_samples_leaf=200 | 15/25 |
| NHANES | DT | R3 | max_depth=8, min_samples_leaf=200 | 7/25 |
| NHANES | LR | R1 | C=0.1 | 18/25 |
| NHANES | LR | R2 | C=0.1 | 10/25 |
| NHANES | LR | R3 | C=0.1 | 18/25 |
| NHANES | RF | R1 | max_depth=10, max_features=sqrt, min_samples_leaf=10 | 9/25 |
| NHANES | RF | R2 | max_depth=10, max_features=0.5, min_samples_leaf=50 | 25/25 |
| NHANES | RF | R3 | max_depth=10, max_features=0.5, min_samples_leaf=50 | 12/25 |
| NHANES | XGB | R1 | colsample_bytree=0.85, learning_rate=0.03, max_depth=5, min_child_weight=10, subsample=0.7 | 9/25 |
| NHANES | XGB | R2 | colsample_bytree=0.85, learning_rate=0.03, max_depth=5, min_child_weight=10, subsample=0.7 | 25/25 |
| NHANES | XGB | R3 | colsample_bytree=0.85, learning_rate=0.03, max_depth=5, min_child_weight=10, subsample=0.7 | 15/25 |

# Supplementary Methods

## M1. Data preparation

Kaggle data: the patient identifier is removed, age is converted from days to years and BMI is computed as weight (kg) divided by height (m) squared. Duplicates and implausible records are removed in the order of Supplementary Table S1; diastolic pressure outside 40–150 mmHg is the most frequent problem (1,015 records), as the dataset contains negative or four-digit pressures.

Framingham data: education is not used, and the records complete on the 14 predictors and the outcome are kept (489 records with missing values, mainly glucose); one record has an implausible systolic pressure. Height and weight are not available, and BMI is provided directly. A sensitivity analysis replaces the complete-case analysis by median and mode imputation fitted inside each training fold (4,239 participants, 643 events).

NHANES data: examined participants aged 40–79 years, eligible for the mortality linkage and without self-reported prior CVD are included (Supplementary Table S1). Systolic and diastolic pressures are the means of the available readings (diastolic readings of 0 mmHg are treated as missing). Diabetes is a self-reported diagnosis or HbA1c ≥ 6.5%. Smoking status and cigarettes per day come from the smoking questionnaire, and blood-pressure medication from the question on current prescribed antihypertensive medication. Cardiovascular death is a death with heart disease (ICD-10 I00–I09, I11, I13, I20–I51) or cerebrovascular disease (I60–I69) as the underlying cause within 108 months of the examination, as coded in the public-use linked mortality files; participants alive or dead from other causes within this period are non-events. The follow-up time is counted from the examination; 21 participants alive at the end of follow-up were followed for 105 to 107 months and are treated as non-events, and no death in the cohort has an unknown cause. Cigarettes per day are set to 0 for non-smokers. All predictors come from the baseline examination, laboratory and questionnaire files of the same cycle, and not from the mortality files. Survey weights are not used, as the aim is a comparison of representations within the analysed sample. The public-use linked mortality files modify the follow-up time or the cause of death of a small number of records to protect confidentiality (reference [46] of the main text).

## M2. Data-driven categories (R7)

Inside each training fold, including the inner tuning folds, blood pressure is discretized into the quartiles of systolic and diastolic pressure, and the higher of the two levels is assigned, as in the guideline rule; BMI is discretized into quartiles and age into tertiles. On the Framingham data, cholesterol and glucose are discretized into tertiles and summed; on the NHANES data, total cholesterol and HbA1c are discretized into tertiles and an HDL cholesterol below its lowest tertile counts as one risk factor. Smokers are split at the median number of cigarettes per day among the smokers of the training fold. On the Kaggle data, the metabolic and lifestyle scores are unchanged, as they are built from dataset categories and binary flags. The composite index of R7 is the mean of the five normalized components. When quantiles coincide, as for the Kaggle blood pressures recorded in steps of 10 mmHg, the number of levels is smaller.

## M3. Models and search spaces

Logistic regression uses an L2 penalty (C ∈ {0.01, 0.1, 1, 10}, maximum 2,000 iterations) on standardized features. The decision tree searches max_depth ∈ {4, 6, 8, 10, 12} and min_samples_leaf ∈ {20, 50, 100, 200}. Random forest uses 200 trees and searches max_depth ∈ {8, 10, 12, none}, min_samples_leaf ∈ {5, 10, 20, 50} and max_features ∈ {√p, 0.5p}. XGBoost uses 300 trees with the histogram method and searches max_depth ∈ {3, 4, 5, 6}, learning rate ∈ {0.03, 0.05, 0.1}, subsample and colsample_bytree ∈ {0.7, 0.85, 1.0} and min_child_weight ∈ {1, 5, 10}. For R6, interaction terms are generated and standardized inside the pipeline. For the larger tuning budget, XGBoost on the Kaggle data uses 24 configurations and an inner subsample of 30,000 records for R1, R2 and R3 on the five folds of the first repeat.

## M4. Learning curve

Within each of the 25 outer folds, the training fold is subsampled with stratification to 1%, 5%, 10%, 25%, 50% and 100% of its records (about 550 to 54,800 records), tuned and trained as in the main experiment and evaluated on the full validation fold. Random forest is excluded to reduce the execution time. Differences are tested with the corrected t-test using the subsample size as n_train, which is conservative at the smallest sizes, and Holm-adjusted across sizes and models.

## M5. Explanations

The three patients of Table 8 are taken from the validation set of the first Kaggle fold: the patient with CVD with the highest sum of the risks predicted by XGBoost with R1 and R2, the patient without CVD with the lowest sum, and, among the patients with a predicted risk between 0.4 and 0.6 under R1, the patient for whom the two models disagree the most. The local stability analysis uses 500 patients drawn once at random; each patient belongs to the validation set of exactly one fold in each repeat and thus receives five explanations, which are compared by Kendall's τ, by the agreement on the most important feature and by the overlap of the three most important features.

## M6. Point score

Logistic regression is fitted on indicator variables of the concept levels, where the metabolic and lifestyle scores are replaced by the individual risk factors (Kaggle: cholesterol and glucose categories, smoking, alcohol and inactivity; Framingham: cholesterol and glucose categories, smoking and heavy smoking; NHANES: cholesterol category, low HDL, glycemic category, smoking and heavy smoking). The coefficients are divided by the largest absolute coefficient, multiplied by 5 and rounded to integers. The total score is converted into a risk by a logistic regression on the score fitted on the training fold. The illustrative scores of Supplementary Table S16 are fitted on all records.

## M7. Pooled cohort equations

The 10-year risk of atherosclerotic cardiovascular disease is computed with the sex- and race-specific equations of Goff et al. (reference [57] of the main text), using the equations for African American participants for non-Hispanic Black participants and the equations for white participants otherwise. Our implementation reproduces the worked examples of the original publication (2.1%, 3.0%, 5.4% and 6.1%, against 2.1%, 3.0%, 5.3% and 6.1% published, the difference being due to rounding). Non-Hispanic Black participants are identified from the NHANES race and ethnicity variable, which is used only for this analysis. The equations predict the 10-year risk of fatal and non-fatal atherosclerotic events, whereas our outcome is 9-year cardiovascular death. A logistic recalibration of the linear predictor is fitted on each training fold; as it is monotonic, it changes the calibration but not the AUC.

## M8. Transportability (H5)

For each pair of datasets, T1 contains the raw variables measured in the same way in both datasets; T2 contains the same variables as concepts; T3 adds the concepts that are measured differently in the two datasets. For NHANES and Framingham, T1 contains age, sex, systolic and diastolic pressure, BMI, smoking, cigarettes per day, total cholesterol, blood-pressure medication and diabetes; T2 contains sex, age group, blood-pressure category, BMI category, smoking, heavy smoking, cholesterol category, blood-pressure medication and diabetes; and T3 replaces diabetes by the glycemic category (glucose for Framingham, HbA1c for NHANES). For the pairs involving the Kaggle data, T1 contains age, sex, blood pressure, BMI and smoking, T2 the corresponding concepts, and T3 adds the cholesterol and glycemic categories (Kaggle categories, or categories derived from the measured values). Logistic regression and XGBoost, including standardization, are tuned and fitted on the full source dataset only with the procedure of Section 3.4 and evaluated on the full target dataset, so that no information from the target is used. The transport loss is the difference between the AUC obtained by 5-fold cross-validation within the target and the external AUC. Differences between representations are estimated with 95% intervals from 1,000 bootstrap samples of the target; these intervals are nominal and not adjusted for multiplicity.

## M9. Uniqueness (H6)

For each dataset and for the predictors of R1 and R2, records are grouped by identical combinations of predictor values. We report the proportion of records in groups of size 1 (unique), in groups of size smaller than 5, the number of distinct profiles and the median group size, computed over records (record-weighted). Age is rounded to whole years in the Kaggle data. The analysis measures uniqueness, which is a precondition for re-identification, and not the success of an actual attack.

## M10. Measurement error (H7)

The models of R1, R2 and R3 (logistic regression and XGBoost) are trained on the clean training folds of the first repeat with the hyperparameters of the main experiment. Gaussian error is added to the continuous variables of the validation fold at three levels (low, moderate, high): standard deviations of 2.5, 5 and 10 mmHg for systolic pressure, 1.5, 3 and 6 mmHg for diastolic pressure, 0.5, 1 and 2 kg/m^2^ for BMI, 1, 2 and 4 cm for height and 0.5, 1 and 2 kg for weight (Kaggle, where BMI is recomputed), 0.1, 0.2 and 0.4% for HbA1c, and coefficients of variation of 3, 6 and 12% for total cholesterol, HDL cholesterol and glucose. The semantic features are recomputed from the noisy values, and each level is repeated with 10 draws per fold. These levels define a simulation scenario and are not estimates of the measurement error of the datasets.

## Table S5. All metrics of the eight representations (mean ± SD over 25 folds)

| Dataset | Model | Representation | ROC-AUC | PR-AUC | F1 | Accuracy | Recall | Specificity | Brier |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Kaggle | DT | R1 | 0.794 ± 0.004 | 0.770 ± 0.005 | 0.712 ± 0.007 | 0.731 ± 0.003 | 0.674 ± 0.019 | 0.786 ± 0.020 | 0.183 ± 0.002 |
| Kaggle | DT | R2 | 0.772 ± 0.005 | 0.736 ± 0.007 | 0.695 ± 0.007 | 0.714 ± 0.005 | 0.659 ± 0.015 | 0.768 ± 0.015 | 0.193 ± 0.002 |
| Kaggle | DT | R3 | 0.794 ± 0.004 | 0.772 ± 0.006 | 0.714 ± 0.005 | 0.732 ± 0.004 | 0.678 ± 0.014 | 0.784 ± 0.015 | 0.183 ± 0.002 |
| Kaggle | DT | R4 | 0.794 ± 0.004 | 0.769 ± 0.005 | 0.712 ± 0.008 | 0.731 ± 0.003 | 0.674 ± 0.023 | 0.786 ± 0.022 | 0.183 ± 0.002 |
| Kaggle | DT | R5 | 0.794 ± 0.004 | 0.770 ± 0.007 | 0.714 ± 0.007 | 0.730 ± 0.004 | 0.681 ± 0.019 | 0.779 ± 0.019 | 0.183 ± 0.002 |
| Kaggle | DT | R6 | 0.793 ± 0.004 | 0.770 ± 0.008 | 0.712 ± 0.009 | 0.729 ± 0.004 | 0.678 ± 0.022 | 0.780 ± 0.018 | 0.184 ± 0.002 |
| Kaggle | DT | R7 | 0.771 ± 0.005 | 0.736 ± 0.007 | 0.700 ± 0.006 | 0.716 ± 0.004 | 0.669 ± 0.013 | 0.762 ± 0.012 | 0.193 ± 0.002 |
| Kaggle | DT | R8 | 0.777 ± 0.004 | 0.752 ± 0.007 | 0.706 ± 0.006 | 0.715 ± 0.004 | 0.690 ± 0.019 | 0.740 ± 0.022 | 0.192 ± 0.002 |
| Kaggle | LR | R1 | 0.791 ± 0.004 | 0.771 ± 0.006 | 0.708 ± 0.004 | 0.727 ± 0.003 | 0.667 ± 0.005 | 0.786 ± 0.005 | 0.187 ± 0.002 |
| Kaggle | LR | R2 | 0.760 ± 0.005 | 0.729 ± 0.007 | 0.702 ± 0.004 | 0.704 ± 0.004 | 0.706 ± 0.006 | 0.702 ± 0.004 | 0.202 ± 0.002 |
| Kaggle | LR | R3 | 0.791 ± 0.004 | 0.770 ± 0.006 | 0.709 ± 0.003 | 0.728 ± 0.003 | 0.671 ± 0.005 | 0.783 ± 0.004 | 0.187 ± 0.002 |
| Kaggle | LR | R4 | 0.791 ± 0.004 | 0.770 ± 0.006 | 0.709 ± 0.003 | 0.728 ± 0.003 | 0.671 ± 0.005 | 0.783 ± 0.004 | 0.187 ± 0.002 |
| Kaggle | LR | R5 | 0.791 ± 0.004 | 0.771 ± 0.006 | 0.708 ± 0.003 | 0.727 ± 0.003 | 0.667 ± 0.005 | 0.786 ± 0.005 | 0.187 ± 0.002 |
| Kaggle | LR | R6 | 0.797 ± 0.004 | 0.777 ± 0.005 | 0.722 ± 0.003 | 0.731 ± 0.002 | 0.706 ± 0.005 | 0.755 ± 0.004 | 0.184 ± 0.002 |
| Kaggle | LR | R7 | 0.767 ± 0.005 | 0.736 ± 0.006 | 0.701 ± 0.004 | 0.714 ± 0.003 | 0.679 ± 0.005 | 0.747 ± 0.005 | 0.197 ± 0.002 |
| Kaggle | LR | R8 | 0.781 ± 0.004 | 0.759 ± 0.006 | 0.707 ± 0.003 | 0.721 ± 0.003 | 0.679 ± 0.004 | 0.763 ± 0.004 | 0.191 ± 0.002 |
| Kaggle | RF | R1 | 0.801 ± 0.004 | 0.782 ± 0.006 | 0.716 ± 0.004 | 0.734 ± 0.003 | 0.678 ± 0.007 | 0.789 ± 0.006 | 0.181 ± 0.002 |
| Kaggle | RF | R2 | 0.773 ± 0.005 | 0.739 ± 0.006 | 0.695 ± 0.005 | 0.715 ± 0.004 | 0.656 ± 0.007 | 0.773 ± 0.005 | 0.192 ± 0.002 |
| Kaggle | RF | R3 | 0.800 ± 0.004 | 0.782 ± 0.005 | 0.716 ± 0.004 | 0.734 ± 0.003 | 0.679 ± 0.006 | 0.789 ± 0.006 | 0.181 ± 0.002 |
| Kaggle | RF | R4 | 0.800 ± 0.004 | 0.782 ± 0.006 | 0.717 ± 0.003 | 0.734 ± 0.003 | 0.681 ± 0.006 | 0.787 ± 0.006 | 0.181 ± 0.002 |
| Kaggle | RF | R5 | 0.800 ± 0.004 | 0.783 ± 0.005 | 0.717 ± 0.005 | 0.734 ± 0.003 | 0.681 ± 0.011 | 0.786 ± 0.008 | 0.181 ± 0.002 |
| Kaggle | RF | R6 | 0.801 ± 0.004 | 0.782 ± 0.005 | 0.719 ± 0.003 | 0.734 ± 0.003 | 0.686 ± 0.005 | 0.782 ± 0.006 | 0.181 ± 0.002 |
| Kaggle | RF | R7 | 0.773 ± 0.005 | 0.739 ± 0.006 | 0.702 ± 0.004 | 0.717 ± 0.004 | 0.674 ± 0.007 | 0.758 ± 0.006 | 0.192 ± 0.002 |
| Kaggle | RF | R8 | 0.790 ± 0.004 | 0.769 ± 0.006 | 0.713 ± 0.004 | 0.726 ± 0.003 | 0.690 ± 0.006 | 0.761 ± 0.005 | 0.186 ± 0.002 |
| Kaggle | XGB | R1 | 0.801 ± 0.003 | 0.782 ± 0.005 | 0.720 ± 0.003 | 0.735 ± 0.003 | 0.690 ± 0.006 | 0.779 ± 0.004 | 0.181 ± 0.002 |
| Kaggle | XGB | R2 | 0.774 ± 0.005 | 0.741 ± 0.006 | 0.698 ± 0.005 | 0.715 ± 0.004 | 0.666 ± 0.009 | 0.763 ± 0.009 | 0.192 ± 0.002 |
| Kaggle | XGB | R3 | 0.801 ± 0.004 | 0.782 ± 0.005 | 0.718 ± 0.003 | 0.734 ± 0.003 | 0.685 ± 0.005 | 0.782 ± 0.005 | 0.181 ± 0.002 |
| Kaggle | XGB | R4 | 0.801 ± 0.004 | 0.782 ± 0.005 | 0.719 ± 0.003 | 0.735 ± 0.003 | 0.684 ± 0.005 | 0.785 ± 0.004 | 0.181 ± 0.002 |
| Kaggle | XGB | R5 | 0.801 ± 0.004 | 0.783 ± 0.005 | 0.719 ± 0.003 | 0.735 ± 0.003 | 0.687 ± 0.005 | 0.781 ± 0.005 | 0.180 ± 0.002 |
| Kaggle | XGB | R6 | 0.802 ± 0.004 | 0.783 ± 0.005 | 0.719 ± 0.004 | 0.734 ± 0.003 | 0.688 ± 0.005 | 0.780 ± 0.004 | 0.180 ± 0.002 |
| Kaggle | XGB | R7 | 0.774 ± 0.005 | 0.741 ± 0.006 | 0.700 ± 0.004 | 0.717 ± 0.004 | 0.667 ± 0.006 | 0.765 ± 0.004 | 0.192 ± 0.002 |
| Kaggle | XGB | R8 | 0.789 ± 0.004 | 0.767 ± 0.005 | 0.713 ± 0.003 | 0.723 ± 0.003 | 0.696 ± 0.004 | 0.750 ± 0.004 | 0.187 ± 0.002 |
| Framingham | DT | R1 | 0.682 ± 0.024 | 0.261 ± 0.022 | 0.348 ± 0.023 | 0.626 ± 0.048 | 0.653 ± 0.067 | 0.622 ± 0.065 | 0.123 ± 0.003 |
| Framingham | DT | R2 | 0.695 ± 0.026 | 0.269 ± 0.025 | 0.360 ± 0.021 | 0.629 ± 0.038 | 0.683 ± 0.044 | 0.619 ± 0.049 | 0.122 ± 0.003 |
| Framingham | DT | R3 | 0.694 ± 0.027 | 0.260 ± 0.027 | 0.358 ± 0.023 | 0.608 ± 0.044 | 0.716 ± 0.072 | 0.588 ± 0.060 | 0.122 ± 0.004 |
| Framingham | DT | R4 | 0.682 ± 0.024 | 0.260 ± 0.020 | 0.348 ± 0.023 | 0.627 ± 0.048 | 0.652 ± 0.067 | 0.622 ± 0.065 | 0.123 ± 0.003 |
| Framingham | DT | R5 | 0.680 ± 0.025 | 0.257 ± 0.023 | 0.346 ± 0.024 | 0.612 ± 0.051 | 0.672 ± 0.070 | 0.601 ± 0.069 | 0.123 ± 0.003 |
| Framingham | DT | R6 | 0.700 ± 0.027 | 0.274 ± 0.020 | 0.366 ± 0.026 | 0.642 ± 0.047 | 0.674 ± 0.061 | 0.636 ± 0.062 | 0.121 ± 0.004 |
| Framingham | DT | R7 | 0.674 ± 0.019 | 0.250 ± 0.016 | 0.344 ± 0.017 | 0.617 ± 0.039 | 0.656 ± 0.050 | 0.610 ± 0.052 | 0.123 ± 0.002 |
| Framingham | DT | R8 | 0.670 ± 0.023 | 0.246 ± 0.019 | 0.346 ± 0.025 | 0.618 ± 0.036 | 0.662 ± 0.062 | 0.610 ± 0.047 | 0.124 ± 0.003 |
| Framingham | LR | R1 | 0.730 ± 0.019 | 0.348 ± 0.033 | 0.383 ± 0.018 | 0.669 ± 0.015 | 0.675 ± 0.036 | 0.668 ± 0.017 | 0.117 ± 0.003 |
| Framingham | LR | R2 | 0.711 ± 0.017 | 0.301 ± 0.029 | 0.369 ± 0.019 | 0.637 ± 0.018 | 0.696 ± 0.043 | 0.627 ± 0.022 | 0.120 ± 0.002 |
| Framingham | LR | R3 | 0.727 ± 0.019 | 0.347 ± 0.033 | 0.383 ± 0.018 | 0.664 ± 0.015 | 0.685 ± 0.039 | 0.660 ± 0.019 | 0.117 ± 0.003 |
| Framingham | LR | R4 | 0.729 ± 0.019 | 0.346 ± 0.033 | 0.382 ± 0.019 | 0.663 ± 0.016 | 0.684 ± 0.039 | 0.660 ± 0.019 | 0.117 ± 0.003 |
| Framingham | LR | R5 | 0.730 ± 0.019 | 0.349 ± 0.032 | 0.383 ± 0.020 | 0.670 ± 0.015 | 0.674 ± 0.036 | 0.669 ± 0.016 | 0.117 ± 0.003 |
| Framingham | LR | R6 | 0.726 ± 0.019 | 0.339 ± 0.030 | 0.383 ± 0.020 | 0.677 ± 0.015 | 0.658 ± 0.037 | 0.681 ± 0.017 | 0.117 ± 0.003 |
| Framingham | LR | R7 | 0.708 ± 0.017 | 0.308 ± 0.026 | 0.356 ± 0.020 | 0.625 ± 0.019 | 0.682 ± 0.039 | 0.614 ± 0.021 | 0.120 ± 0.002 |
| Framingham | LR | R8 | 0.718 ± 0.019 | 0.323 ± 0.025 | 0.373 ± 0.022 | 0.658 ± 0.016 | 0.668 ± 0.042 | 0.657 ± 0.017 | 0.119 ± 0.002 |
| Framingham | RF | R1 | 0.716 ± 0.020 | 0.332 ± 0.029 | 0.375 ± 0.017 | 0.643 ± 0.021 | 0.703 ± 0.028 | 0.632 ± 0.024 | 0.118 ± 0.002 |
| Framingham | RF | R2 | 0.712 ± 0.019 | 0.301 ± 0.025 | 0.363 ± 0.013 | 0.619 ± 0.020 | 0.711 ± 0.029 | 0.603 ± 0.025 | 0.120 ± 0.002 |
| Framingham | RF | R3 | 0.719 ± 0.019 | 0.331 ± 0.029 | 0.370 ± 0.015 | 0.630 ± 0.019 | 0.712 ± 0.025 | 0.616 ± 0.023 | 0.118 ± 0.002 |
| Framingham | RF | R4 | 0.718 ± 0.020 | 0.331 ± 0.030 | 0.376 ± 0.016 | 0.643 ± 0.017 | 0.704 ± 0.028 | 0.632 ± 0.020 | 0.118 ± 0.002 |
| Framingham | RF | R5 | 0.715 ± 0.020 | 0.324 ± 0.026 | 0.376 ± 0.020 | 0.648 ± 0.020 | 0.694 ± 0.031 | 0.640 ± 0.021 | 0.119 ± 0.002 |
| Framingham | RF | R6 | 0.723 ± 0.020 | 0.343 ± 0.032 | 0.381 ± 0.017 | 0.651 ± 0.020 | 0.704 ± 0.025 | 0.642 ± 0.023 | 0.117 ± 0.003 |
| Framingham | RF | R7 | 0.701 ± 0.015 | 0.298 ± 0.021 | 0.356 ± 0.016 | 0.614 ± 0.018 | 0.700 ± 0.037 | 0.598 ± 0.021 | 0.120 ± 0.001 |
| Framingham | RF | R8 | 0.702 ± 0.020 | 0.296 ± 0.023 | 0.357 ± 0.017 | 0.614 ± 0.017 | 0.703 ± 0.039 | 0.598 ± 0.021 | 0.120 ± 0.002 |
| Framingham | XGB | R1 | 0.711 ± 0.018 | 0.328 ± 0.024 | 0.375 ± 0.018 | 0.671 ± 0.016 | 0.647 ± 0.031 | 0.675 ± 0.017 | 0.119 ± 0.002 |
| Framingham | XGB | R2 | 0.711 ± 0.019 | 0.306 ± 0.031 | 0.370 ± 0.018 | 0.646 ± 0.020 | 0.683 ± 0.038 | 0.639 ± 0.025 | 0.120 ± 0.003 |
| Framingham | XGB | R3 | 0.713 ± 0.017 | 0.328 ± 0.025 | 0.372 ± 0.017 | 0.663 ± 0.014 | 0.656 ± 0.028 | 0.664 ± 0.016 | 0.119 ± 0.003 |
| Framingham | XGB | R4 | 0.710 ± 0.018 | 0.325 ± 0.022 | 0.374 ± 0.017 | 0.671 ± 0.015 | 0.644 ± 0.032 | 0.676 ± 0.017 | 0.119 ± 0.002 |
| Framingham | XGB | R5 | 0.709 ± 0.017 | 0.324 ± 0.025 | 0.374 ± 0.017 | 0.674 ± 0.015 | 0.641 ± 0.032 | 0.680 ± 0.018 | 0.119 ± 0.002 |
| Framingham | XGB | R6 | 0.716 ± 0.018 | 0.332 ± 0.027 | 0.379 ± 0.015 | 0.679 ± 0.014 | 0.643 ± 0.030 | 0.685 ± 0.017 | 0.119 ± 0.003 |
| Framingham | XGB | R7 | 0.697 ± 0.017 | 0.299 ± 0.025 | 0.357 ± 0.017 | 0.637 ± 0.017 | 0.662 ± 0.036 | 0.633 ± 0.021 | 0.121 ± 0.003 |
| Framingham | XGB | R8 | 0.694 ± 0.020 | 0.294 ± 0.027 | 0.357 ± 0.018 | 0.653 ± 0.017 | 0.632 ± 0.038 | 0.657 ± 0.021 | 0.122 ± 0.003 |
| NHANES | DT | R1 | 0.726 ± 0.032 | 0.060 ± 0.010 | 0.090 ± 0.013 | 0.716 ± 0.065 | 0.625 ± 0.095 | 0.718 ± 0.068 | 0.021 ± 0.000 |
| NHANES | DT | R2 | 0.711 ± 0.029 | 0.046 ± 0.006 | 0.077 ± 0.005 | 0.619 ± 0.031 | 0.722 ± 0.074 | 0.616 ± 0.033 | 0.021 ± 0.000 |
| NHANES | DT | R3 | 0.738 ± 0.034 | 0.061 ± 0.009 | 0.095 ± 0.011 | 0.717 ± 0.045 | 0.668 ± 0.075 | 0.718 ± 0.047 | 0.021 ± 0.000 |
| NHANES | DT | R4 | 0.729 ± 0.029 | 0.060 ± 0.010 | 0.091 ± 0.011 | 0.721 ± 0.057 | 0.628 ± 0.101 | 0.724 ± 0.061 | 0.021 ± 0.000 |
| NHANES | DT | R5 | 0.730 ± 0.036 | 0.064 ± 0.009 | 0.093 ± 0.011 | 0.727 ± 0.052 | 0.628 ± 0.081 | 0.729 ± 0.055 | 0.021 ± 0.000 |
| NHANES | DT | R6 | 0.725 ± 0.027 | 0.059 ± 0.011 | 0.090 ± 0.011 | 0.708 ± 0.063 | 0.645 ± 0.107 | 0.710 ± 0.067 | 0.021 ± 0.000 |
| NHANES | DT | R7 | 0.736 ± 0.027 | 0.053 ± 0.007 | 0.087 ± 0.008 | 0.679 ± 0.037 | 0.689 ± 0.067 | 0.679 ± 0.039 | 0.021 ± 0.000 |
| NHANES | DT | R8 | 0.722 ± 0.031 | 0.061 ± 0.009 | 0.085 ± 0.008 | 0.688 ± 0.035 | 0.657 ± 0.076 | 0.688 ± 0.037 | 0.021 ± 0.000 |
| NHANES | LR | R1 | 0.798 ± 0.019 | 0.116 ± 0.030 | 0.099 ± 0.006 | 0.694 ± 0.020 | 0.759 ± 0.035 | 0.693 ± 0.020 | 0.021 ± 0.000 |
| NHANES | LR | R2 | 0.744 ± 0.019 | 0.059 ± 0.006 | 0.080 ± 0.004 | 0.614 ± 0.012 | 0.763 ± 0.049 | 0.610 ± 0.013 | 0.021 ± 0.000 |
| NHANES | LR | R3 | 0.797 ± 0.019 | 0.115 ± 0.029 | 0.101 ± 0.005 | 0.709 ± 0.017 | 0.741 ± 0.042 | 0.709 ± 0.018 | 0.021 ± 0.000 |
| NHANES | LR | R4 | 0.798 ± 0.019 | 0.116 ± 0.029 | 0.101 ± 0.005 | 0.707 ± 0.020 | 0.745 ± 0.046 | 0.706 ± 0.021 | 0.021 ± 0.000 |
| NHANES | LR | R5 | 0.798 ± 0.019 | 0.116 ± 0.029 | 0.101 ± 0.005 | 0.706 ± 0.009 | 0.752 ± 0.035 | 0.705 ± 0.009 | 0.021 ± 0.000 |
| NHANES | LR | R6 | 0.795 ± 0.019 | 0.107 ± 0.026 | 0.101 ± 0.005 | 0.709 ± 0.015 | 0.743 ± 0.040 | 0.709 ± 0.016 | 0.021 ± 0.000 |
| NHANES | LR | R7 | 0.759 ± 0.019 | 0.066 ± 0.009 | 0.086 ± 0.005 | 0.638 ± 0.013 | 0.772 ± 0.048 | 0.635 ± 0.013 | 0.021 ± 0.000 |
| NHANES | LR | R8 | 0.796 ± 0.020 | 0.106 ± 0.024 | 0.100 ± 0.005 | 0.706 ± 0.012 | 0.745 ± 0.045 | 0.705 ± 0.013 | 0.021 ± 0.000 |
| NHANES | RF | R1 | 0.783 ± 0.024 | 0.095 ± 0.024 | 0.093 ± 0.005 | 0.687 ± 0.009 | 0.729 ± 0.054 | 0.687 ± 0.010 | 0.021 ± 0.000 |
| NHANES | RF | R2 | 0.715 ± 0.023 | 0.052 ± 0.007 | 0.075 ± 0.003 | 0.615 ± 0.017 | 0.712 ± 0.044 | 0.613 ± 0.018 | 0.021 ± 0.000 |
| NHANES | RF | R3 | 0.785 ± 0.022 | 0.094 ± 0.024 | 0.093 ± 0.006 | 0.686 ± 0.009 | 0.733 ± 0.053 | 0.685 ± 0.010 | 0.021 ± 0.000 |
| NHANES | RF | R4 | 0.785 ± 0.024 | 0.093 ± 0.025 | 0.093 ± 0.005 | 0.684 ± 0.012 | 0.739 ± 0.055 | 0.682 ± 0.013 | 0.021 ± 0.000 |
| NHANES | RF | R5 | 0.781 ± 0.025 | 0.093 ± 0.022 | 0.095 ± 0.006 | 0.691 ± 0.013 | 0.734 ± 0.059 | 0.690 ± 0.014 | 0.021 ± 0.000 |
| NHANES | RF | R6 | 0.792 ± 0.023 | 0.098 ± 0.024 | 0.100 ± 0.007 | 0.711 ± 0.018 | 0.728 ± 0.062 | 0.711 ± 0.019 | 0.021 ± 0.000 |
| NHANES | RF | R7 | 0.752 ± 0.024 | 0.067 ± 0.014 | 0.088 ± 0.006 | 0.662 ± 0.013 | 0.741 ± 0.045 | 0.660 ± 0.014 | 0.021 ± 0.000 |
| NHANES | RF | R8 | 0.787 ± 0.025 | 0.098 ± 0.018 | 0.092 ± 0.005 | 0.675 ± 0.017 | 0.748 ± 0.064 | 0.673 ± 0.019 | 0.021 ± 0.000 |
| NHANES | XGB | R1 | 0.790 ± 0.021 | 0.092 ± 0.018 | 0.107 ± 0.008 | 0.747 ± 0.010 | 0.688 ± 0.058 | 0.748 ± 0.010 | 0.021 ± 0.000 |
| NHANES | XGB | R2 | 0.727 ± 0.020 | 0.053 ± 0.008 | 0.080 ± 0.005 | 0.655 ± 0.017 | 0.683 ± 0.055 | 0.655 ± 0.018 | 0.021 ± 0.000 |
| NHANES | XGB | R3 | 0.787 ± 0.021 | 0.090 ± 0.017 | 0.106 ± 0.007 | 0.749 ± 0.010 | 0.678 ± 0.051 | 0.750 ± 0.011 | 0.021 ± 0.000 |
| NHANES | XGB | R4 | 0.787 ± 0.021 | 0.092 ± 0.021 | 0.105 ± 0.008 | 0.746 ± 0.010 | 0.674 ± 0.057 | 0.748 ± 0.010 | 0.021 ± 0.000 |
| NHANES | XGB | R5 | 0.790 ± 0.022 | 0.093 ± 0.016 | 0.107 ± 0.007 | 0.748 ± 0.010 | 0.685 ± 0.057 | 0.749 ± 0.011 | 0.021 ± 0.000 |
| NHANES | XGB | R6 | 0.791 ± 0.022 | 0.094 ± 0.019 | 0.112 ± 0.006 | 0.761 ± 0.013 | 0.688 ± 0.057 | 0.762 ± 0.014 | 0.021 ± 0.000 |
| NHANES | XGB | R7 | 0.755 ± 0.023 | 0.067 ± 0.013 | 0.094 ± 0.007 | 0.703 ± 0.018 | 0.697 ± 0.055 | 0.704 ± 0.018 | 0.021 ± 0.000 |
| NHANES | XGB | R8 | 0.782 ± 0.023 | 0.101 ± 0.021 | 0.101 ± 0.008 | 0.740 ± 0.010 | 0.666 ± 0.059 | 0.742 ± 0.011 | 0.021 ± 0.000 |

## Table S6. Pairwise comparisons of R2 to R6 with R1

Mean difference (first minus second representation); Holm adjustment within each metric and dataset; Wilcoxon p unadjusted; wins: folds (of 25) in which the first representation scored higher. For the Brier score, negative differences favor the first representation.

| Dataset | Metric | Model | Comparison | Difference [95% CI] | p (Holm) | p (Wilcoxon) | Wins |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kaggle | ROC-AUC | LR | R3 vs R1 | −0.0007 [−0.0009, −0.0004] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | LR | R2 vs R1 | −0.0313 [−0.0338, −0.0288] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | LR | R4 vs R1 | −0.0007 [−0.0009, −0.0004] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | LR | R3 vs R4 | −0.0000 [−0.0000, −0.0000] | 0.325 | <0.001 | 1/25 |
| Kaggle | ROC-AUC | LR | R3 vs R5 | −0.0007 [−0.0009, −0.0004] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | LR | R6 vs R1 | +0.0053 [+0.0044, +0.0061] | <0.001 | <0.001 | 25/25 |
| Kaggle | ROC-AUC | DT | R3 vs R1 | +0.0002 [−0.0027, +0.0031] | 1.000 | 0.560 | 14/25 |
| Kaggle | ROC-AUC | DT | R2 vs R1 | −0.0221 [−0.0259, −0.0182] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | DT | R4 vs R1 | −0.0001 [−0.0029, +0.0027] | 1.000 | 0.465 | 13/25 |
| Kaggle | ROC-AUC | DT | R3 vs R4 | +0.0003 [−0.0032, +0.0038] | 1.000 | 0.874 | 11/25 |
| Kaggle | ROC-AUC | DT | R3 vs R5 | +0.0004 [−0.0029, +0.0036] | 1.000 | 0.508 | 13/25 |
| Kaggle | ROC-AUC | DT | R6 vs R1 | −0.0009 [−0.0043, +0.0026] | 1.000 | 0.230 | 11/25 |
| Kaggle | ROC-AUC | RF | R3 vs R1 | −0.0005 [−0.0011, +0.0001] | 1.000 | <0.001 | 4/25 |
| Kaggle | ROC-AUC | RF | R2 vs R1 | −0.0277 [−0.0293, −0.0260] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | RF | R4 vs R1 | −0.0007 [−0.0016, +0.0001] | 1.000 | <0.001 | 5/25 |
| Kaggle | ROC-AUC | RF | R3 vs R4 | +0.0002 [−0.0006, +0.0010] | 1.000 | 0.263 | 14/25 |
| Kaggle | ROC-AUC | RF | R3 vs R5 | −0.0001 [−0.0009, +0.0007] | 1.000 | 0.263 | 10/25 |
| Kaggle | ROC-AUC | RF | R6 vs R1 | +0.0000 [−0.0006, +0.0006] | 1.000 | 0.937 | 11/25 |
| Kaggle | ROC-AUC | XGB | R3 vs R1 | −0.0003 [−0.0007, +0.0002] | 1.000 | 0.002 | 6/25 |
| Kaggle | ROC-AUC | XGB | R2 vs R1 | −0.0270 [−0.0290, −0.0250] | <0.001 | <0.001 | 0/25 |
| Kaggle | ROC-AUC | XGB | R4 vs R1 | −0.0001 [−0.0004, +0.0003] | 1.000 | 0.339 | 11/25 |
| Kaggle | ROC-AUC | XGB | R3 vs R4 | −0.0002 [−0.0007, +0.0003] | 1.000 | 0.030 | 8/25 |
| Kaggle | ROC-AUC | XGB | R3 vs R5 | −0.0005 [−0.0010, +0.0001] | 1.000 | <0.001 | 5/25 |
| Kaggle | ROC-AUC | XGB | R6 vs R1 | +0.0003 [−0.0003, +0.0008] | 1.000 | 0.012 | 20/25 |
| Kaggle | Brier | LR | R3 vs R1 | +0.0001 [+0.0000, +0.0002] | 0.170 | <0.001 | 23/25 |
| Kaggle | Brier | LR | R2 vs R1 | +0.0146 [+0.0137, +0.0156] | <0.001 | <0.001 | 25/25 |
| Kaggle | Brier | LR | R4 vs R1 | +0.0001 [+0.0000, +0.0002] | 0.343 | <0.001 | 22/25 |
| Kaggle | Brier | LR | R3 vs R4 | +0.0000 [−0.0000, +0.0000] | 0.805 | <0.001 | 24/25 |
| Kaggle | Brier | LR | R3 vs R5 | +0.0001 [+0.0000, +0.0002] | 0.537 | <0.001 | 22/25 |
| Kaggle | Brier | LR | R6 vs R1 | −0.0029 [−0.0033, −0.0024] | <0.001 | <0.001 | 0/25 |
| Kaggle | Brier | DT | R3 vs R1 | +0.0001 [−0.0006, +0.0008] | 1.000 | 0.085 | 18/25 |
| Kaggle | Brier | DT | R2 vs R1 | +0.0096 [+0.0083, +0.0108] | <0.001 | <0.001 | 25/25 |
| Kaggle | Brier | DT | R4 vs R1 | −0.0000 [−0.0008, +0.0007] | 1.000 | 0.670 | 10/25 |
| Kaggle | Brier | DT | R3 vs R4 | +0.0001 [−0.0008, +0.0009] | 1.000 | 0.034 | 19/25 |
| Kaggle | Brier | DT | R3 vs R5 | −0.0000 [−0.0009, +0.0008] | 1.000 | 0.895 | 15/25 |
| Kaggle | Brier | DT | R6 vs R1 | +0.0007 [−0.0002, +0.0016] | 1.000 | <0.001 | 20/25 |
| Kaggle | Brier | RF | R3 vs R1 | +0.0000 [−0.0003, +0.0003] | 1.000 | 0.634 | 10/25 |
| Kaggle | Brier | RF | R2 vs R1 | +0.0113 [+0.0106, +0.0121] | <0.001 | <0.001 | 25/25 |
| Kaggle | Brier | RF | R4 vs R1 | +0.0002 [−0.0002, +0.0005] | 1.000 | 0.030 | 17/25 |
| Kaggle | Brier | RF | R3 vs R4 | −0.0002 [−0.0005, +0.0002] | 1.000 | 0.026 | 10/25 |
| Kaggle | Brier | RF | R3 vs R5 | −0.0001 [−0.0005, +0.0003] | 1.000 | 0.578 | 13/25 |
| Kaggle | Brier | RF | R6 vs R1 | −0.0002 [−0.0005, +0.0001] | 1.000 | 0.001 | 5/25 |
| Kaggle | Brier | XGB | R3 vs R1 | +0.0001 [−0.0001, +0.0003] | 1.000 | 0.004 | 19/25 |
| Kaggle | Brier | XGB | R2 vs R1 | +0.0114 [+0.0105, +0.0122] | <0.001 | <0.001 | 25/25 |
| Kaggle | Brier | XGB | R4 vs R1 | +0.0000 [−0.0001, +0.0001] | 1.000 | 0.937 | 13/25 |
| Kaggle | Brier | XGB | R3 vs R4 | +0.0001 [−0.0001, +0.0003] | 1.000 | 0.004 | 18/25 |
| Kaggle | Brier | XGB | R3 vs R5 | +0.0002 [−0.0000, +0.0004] | 0.991 | <0.001 | 22/25 |
| Kaggle | Brier | XGB | R6 vs R1 | −0.0001 [−0.0003, +0.0001] | 1.000 | 0.003 | 4/25 |
| Framingham | ROC-AUC | LR | R3 vs R1 | −0.0026 [−0.0073, +0.0022] | 1.000 | 0.007 | 8/25 |
| Framingham | ROC-AUC | LR | R2 vs R1 | −0.0188 [−0.0299, −0.0077] | 0.044 | <0.001 | 1/25 |
| Framingham | ROC-AUC | LR | R4 vs R1 | −0.0012 [−0.0047, +0.0024] | 1.000 | 0.164 | 12/25 |
| Framingham | ROC-AUC | LR | R3 vs R4 | −0.0014 [−0.0038, +0.0010] | 1.000 | <0.001 | 6/25 |
| Framingham | ROC-AUC | LR | R3 vs R5 | −0.0026 [−0.0075, +0.0023] | 1.000 | 0.005 | 7/25 |
| Framingham | ROC-AUC | LR | R6 vs R1 | −0.0041 [−0.0079, −0.0002] | 0.872 | <0.001 | 2/25 |
| Framingham | ROC-AUC | DT | R3 vs R1 | +0.0113 [−0.0113, +0.0339] | 1.000 | 0.011 | 18/25 |
| Framingham | ROC-AUC | DT | R2 vs R1 | +0.0128 [−0.0156, +0.0412] | 1.000 | 0.052 | 14/25 |
| Framingham | ROC-AUC | DT | R4 vs R1 | −0.0001 [−0.0006, +0.0004] | 1.000 | 0.109 | 0/25 |
| Framingham | ROC-AUC | DT | R3 vs R4 | +0.0115 [−0.0112, +0.0341] | 1.000 | 0.011 | 18/25 |
| Framingham | ROC-AUC | DT | R3 vs R5 | +0.0139 [−0.0092, +0.0370] | 1.000 | 0.004 | 19/25 |
| Framingham | ROC-AUC | DT | R6 vs R1 | +0.0176 [−0.0055, +0.0407] | 1.000 | <0.001 | 20/25 |
| Framingham | ROC-AUC | RF | R3 vs R1 | +0.0030 [−0.0044, +0.0104] | 1.000 | 0.039 | 19/25 |
| Framingham | ROC-AUC | RF | R2 vs R1 | −0.0045 [−0.0211, +0.0121] | 1.000 | 0.164 | 9/25 |
| Framingham | ROC-AUC | RF | R4 vs R1 | +0.0019 [−0.0051, +0.0089] | 1.000 | 0.191 | 14/25 |
| Framingham | ROC-AUC | RF | R3 vs R4 | +0.0011 [−0.0060, +0.0082] | 1.000 | 0.166 | 16/25 |
| Framingham | ROC-AUC | RF | R3 vs R5 | +0.0047 [−0.0045, +0.0139] | 1.000 | 0.011 | 19/25 |
| Framingham | ROC-AUC | RF | R6 vs R1 | +0.0065 [−0.0019, +0.0149] | 1.000 | <0.001 | 20/25 |
| Framingham | ROC-AUC | XGB | R3 vs R1 | +0.0024 [−0.0046, +0.0094] | 1.000 | 0.067 | 16/25 |
| Framingham | ROC-AUC | XGB | R2 vs R1 | +0.0005 [−0.0186, +0.0195] | 1.000 | 0.916 | 12/25 |
| Framingham | ROC-AUC | XGB | R4 vs R1 | −0.0007 [−0.0044, +0.0031] | 1.000 | 0.312 | 10/25 |
| Framingham | ROC-AUC | XGB | R3 vs R4 | +0.0031 [−0.0016, +0.0077] | 1.000 | 0.003 | 19/25 |
| Framingham | ROC-AUC | XGB | R3 vs R5 | +0.0041 [−0.0035, +0.0117] | 1.000 | 0.006 | 19/25 |
| Framingham | ROC-AUC | XGB | R6 vs R1 | +0.0054 [−0.0061, +0.0169] | 1.000 | 0.011 | 18/25 |
| Framingham | Brier | LR | R3 vs R1 | +0.0002 [−0.0003, +0.0008] | 1.000 | 0.059 | 15/25 |
| Framingham | Brier | LR | R2 vs R1 | +0.0030 [+0.0016, +0.0043] | 0.004 | <0.001 | 25/25 |
| Framingham | Brier | LR | R4 vs R1 | +0.0001 [−0.0003, +0.0005] | 1.000 | 0.173 | 14/25 |
| Framingham | Brier | LR | R3 vs R4 | +0.0001 [−0.0002, +0.0004] | 1.000 | 0.027 | 19/25 |
| Framingham | Brier | LR | R3 vs R5 | +0.0002 [−0.0004, +0.0008] | 1.000 | 0.090 | 17/25 |
| Framingham | Brier | LR | R6 vs R1 | +0.0007 [−0.0002, +0.0015] | 1.000 | <0.001 | 20/25 |
| Framingham | Brier | DT | R3 vs R1 | −0.0003 [−0.0045, +0.0038] | 1.000 | 0.339 | 9/25 |
| Framingham | Brier | DT | R2 vs R1 | −0.0007 [−0.0047, +0.0033] | 1.000 | 0.508 | 10/25 |
| Framingham | Brier | DT | R4 vs R1 | +0.0000 [−0.0000, +0.0000] | 1.000 | 0.285 | 2/25 |
| Framingham | Brier | DT | R3 vs R4 | −0.0003 [−0.0045, +0.0038] | 1.000 | 0.339 | 9/25 |
| Framingham | Brier | DT | R3 vs R5 | −0.0006 [−0.0042, +0.0030] | 1.000 | 0.148 | 9/25 |
| Framingham | Brier | DT | R6 vs R1 | −0.0014 [−0.0048, +0.0020] | 1.000 | 0.007 | 5/25 |
| Framingham | Brier | RF | R3 vs R1 | −0.0002 [−0.0010, +0.0007] | 1.000 | 0.164 | 9/25 |
| Framingham | Brier | RF | R2 vs R1 | +0.0014 [−0.0004, +0.0032] | 1.000 | <0.001 | 20/25 |
| Framingham | Brier | RF | R4 vs R1 | −0.0002 [−0.0010, +0.0007] | 1.000 | 0.252 | 12/25 |
| Framingham | Brier | RF | R3 vs R4 | −0.0000 [−0.0009, +0.0008] | 1.000 | 0.525 | 9/25 |
| Framingham | Brier | RF | R3 vs R5 | −0.0005 [−0.0015, +0.0005] | 1.000 | 0.014 | 6/25 |
| Framingham | Brier | RF | R6 vs R1 | −0.0008 [−0.0020, +0.0004] | 1.000 | <0.001 | 6/25 |
| Framingham | Brier | XGB | R3 vs R1 | −0.0001 [−0.0013, +0.0010] | 1.000 | 0.692 | 13/25 |
| Framingham | Brier | XGB | R2 vs R1 | +0.0007 [−0.0020, +0.0035] | 1.000 | 0.156 | 17/25 |
| Framingham | Brier | XGB | R4 vs R1 | +0.0002 [−0.0005, +0.0008] | 1.000 | 0.339 | 13/25 |
| Framingham | Brier | XGB | R3 vs R4 | −0.0003 [−0.0011, +0.0005] | 1.000 | 0.032 | 10/25 |
| Framingham | Brier | XGB | R3 vs R5 | −0.0005 [−0.0018, +0.0009] | 1.000 | 0.134 | 10/25 |
| Framingham | Brier | XGB | R6 vs R1 | −0.0004 [−0.0023, +0.0014] | 1.000 | 0.134 | 8/25 |
| NHANES | ROC-AUC | LR | R3 vs R1 | −0.0016 [−0.0065, +0.0034] | 1.000 | 0.141 | 9/25 |
| NHANES | ROC-AUC | LR | R2 vs R1 | −0.0542 [−0.0756, −0.0328] | <0.001 | <0.001 | 0/25 |
| NHANES | ROC-AUC | LR | R4 vs R1 | −0.0006 [−0.0037, +0.0025] | 1.000 | 0.458 | 11/25 |
| NHANES | ROC-AUC | LR | R3 vs R4 | −0.0010 [−0.0053, +0.0034] | 1.000 | 0.200 | 9/25 |
| NHANES | ROC-AUC | LR | R3 vs R5 | −0.0014 [−0.0067, +0.0040] | 1.000 | 0.716 | 15/25 |
| NHANES | ROC-AUC | LR | R6 vs R1 | −0.0032 [−0.0087, +0.0023] | 1.000 | 0.007 | 9/25 |
| NHANES | ROC-AUC | DT | R3 vs R1 | +0.0120 [−0.0142, +0.0382] | 1.000 | 0.008 | 17/25 |
| NHANES | ROC-AUC | DT | R2 vs R1 | −0.0149 [−0.0614, +0.0315] | 1.000 | 0.096 | 9/25 |
| NHANES | ROC-AUC | DT | R4 vs R1 | +0.0032 [−0.0171, +0.0235] | 1.000 | 0.248 | 10/25 |
| NHANES | ROC-AUC | DT | R3 vs R4 | +0.0088 [−0.0159, +0.0335] | 1.000 | 0.063 | 17/25 |
| NHANES | ROC-AUC | DT | R3 vs R5 | +0.0082 [−0.0225, +0.0388] | 1.000 | 0.182 | 14/25 |
| NHANES | ROC-AUC | DT | R6 vs R1 | −0.0007 [−0.0331, +0.0317] | 1.000 | 0.812 | 11/25 |
| NHANES | ROC-AUC | RF | R3 vs R1 | +0.0011 [−0.0089, +0.0110] | 1.000 | 0.578 | 13/25 |
| NHANES | ROC-AUC | RF | R2 vs R1 | −0.0686 [−0.0978, −0.0394] | 0.001 | <0.001 | 0/25 |
| NHANES | ROC-AUC | RF | R4 vs R1 | +0.0014 [−0.0084, +0.0113] | 1.000 | 0.090 | 18/25 |
| NHANES | ROC-AUC | RF | R3 vs R4 | −0.0004 [−0.0129, +0.0122] | 1.000 | 0.812 | 13/25 |
| NHANES | ROC-AUC | RF | R3 vs R5 | +0.0034 [−0.0078, +0.0146] | 1.000 | 0.156 | 16/25 |
| NHANES | ROC-AUC | RF | R6 vs R1 | +0.0088 [−0.0019, +0.0196] | 1.000 | <0.001 | 20/25 |
| NHANES | ROC-AUC | XGB | R3 vs R1 | −0.0029 [−0.0090, +0.0032] | 1.000 | 0.032 | 10/25 |
| NHANES | ROC-AUC | XGB | R2 vs R1 | −0.0623 [−0.0871, −0.0375] | <0.001 | <0.001 | 0/25 |
| NHANES | ROC-AUC | XGB | R4 vs R1 | −0.0031 [−0.0115, +0.0053] | 1.000 | 0.030 | 8/25 |
| NHANES | ROC-AUC | XGB | R3 vs R4 | +0.0003 [−0.0063, +0.0068] | 1.000 | 0.853 | 14/25 |
| NHANES | ROC-AUC | XGB | R3 vs R5 | −0.0029 [−0.0161, +0.0103] | 1.000 | 0.200 | 8/25 |
| NHANES | ROC-AUC | XGB | R6 vs R1 | +0.0008 [−0.0120, +0.0136] | 1.000 | 0.411 | 15/25 |
| NHANES | Brier | LR | R3 vs R1 | −0.0000 [−0.0001, +0.0001] | 1.000 | 0.353 | 10/25 |
| NHANES | Brier | LR | R2 vs R1 | +0.0006 [+0.0003, +0.0008] | 0.002 | <0.001 | 25/25 |
| NHANES | Brier | LR | R4 vs R1 | −0.0000 [−0.0001, +0.0001] | 1.000 | 0.101 | 9/25 |
| NHANES | Brier | LR | R3 vs R4 | +0.0000 [−0.0001, +0.0001] | 1.000 | 0.045 | 18/25 |
| NHANES | Brier | LR | R3 vs R5 | +0.0000 [−0.0000, +0.0001] | 1.000 | 0.339 | 13/25 |
| NHANES | Brier | LR | R6 vs R1 | +0.0001 [−0.0001, +0.0003] | 1.000 | <0.001 | 21/25 |
| NHANES | Brier | DT | R3 vs R1 | −0.0000 [−0.0003, +0.0002] | 1.000 | 0.381 | 11/25 |
| NHANES | Brier | DT | R2 vs R1 | +0.0001 [−0.0003, +0.0004] | 1.000 | 0.210 | 17/25 |
| NHANES | Brier | DT | R4 vs R1 | −0.0000 [−0.0001, +0.0001] | 1.000 | 0.031 | 4/25 |
| NHANES | Brier | DT | R3 vs R4 | −0.0000 [−0.0002, +0.0002] | 1.000 | 0.833 | 12/25 |
| NHANES | Brier | DT | R3 vs R5 | +0.0000 [−0.0003, +0.0003] | 1.000 | 0.833 | 12/25 |
| NHANES | Brier | DT | R6 vs R1 | +0.0000 [−0.0003, +0.0003] | 1.000 | 0.210 | 16/25 |
| NHANES | Brier | RF | R3 vs R1 | −0.0000 [−0.0001, +0.0001] | 1.000 | 0.791 | 11/25 |
| NHANES | Brier | RF | R2 vs R1 | +0.0004 [+0.0002, +0.0006] | 0.005 | <0.001 | 25/25 |
| NHANES | Brier | RF | R4 vs R1 | +0.0000 [−0.0001, +0.0001] | 1.000 | 0.615 | 11/25 |
| NHANES | Brier | RF | R3 vs R4 | −0.0000 [−0.0001, +0.0001] | 1.000 | 0.426 | 11/25 |
| NHANES | Brier | RF | R3 vs R5 | −0.0000 [−0.0002, +0.0001] | 1.000 | 0.474 | 11/25 |
| NHANES | Brier | RF | R6 vs R1 | −0.0000 [−0.0002, +0.0001] | 1.000 | 0.052 | 7/25 |
| NHANES | Brier | XGB | R3 vs R1 | +0.0000 [−0.0001, +0.0002] | 1.000 | 0.275 | 14/25 |
| NHANES | Brier | XGB | R2 vs R1 | +0.0003 [+0.0000, +0.0007] | 1.000 | <0.001 | 22/25 |
| NHANES | Brier | XGB | R4 vs R1 | +0.0000 [−0.0001, +0.0001] | 1.000 | 0.381 | 16/25 |
| NHANES | Brier | XGB | R3 vs R4 | +0.0000 [−0.0001, +0.0001] | 1.000 | 0.367 | 12/25 |
| NHANES | Brier | XGB | R3 vs R5 | +0.0001 [−0.0001, +0.0002] | 1.000 | 0.090 | 16/25 |
| NHANES | Brier | XGB | R6 vs R1 | +0.0000 [−0.0002, +0.0003] | 1.000 | 0.339 | 13/25 |

## Table S7. Equivalence tests with three margins (ROC-AUC)

Two one-sided tests; equivalence is concluded when the Holm-adjusted p-value is below 0.05, that is, when the 90% corrected confidence interval lies inside the margin. Holm adjustment within each dataset and margin.

| Dataset | Comparison | Model | Difference [90% CI] | ±0.0025 | ±0.005 | ±0.01 |
| --- | --- | --- | --- | --- | --- | --- |
| Kaggle | R3 vs R1 | LR | −0.0007 [−0.0009, −0.0005] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R1 | DT | +0.0002 [−0.0022, +0.0026] | No (0.232) | Yes (0.005) | Yes (<0.001) |
| Kaggle | R3 vs R1 | RF | −0.0005 [−0.0010, −0.0000] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R1 | XGB | −0.0003 [−0.0007, +0.0001] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R4 vs R1 | LR | −0.0007 [−0.0009, −0.0004] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R4 vs R1 | DT | −0.0001 [−0.0024, +0.0022] | No (0.225) | Yes (0.004) | Yes (<0.001) |
| Kaggle | R4 vs R1 | RF | −0.0007 [−0.0014, −0.0000] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R4 vs R1 | XGB | −0.0001 [−0.0004, +0.0002] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R5 vs R1 | LR | −0.0000 [−0.0000, +0.0000] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R5 vs R1 | DT | −0.0001 [−0.0026, +0.0023] | No (0.232) | Yes (0.005) | Yes (<0.001) |
| Kaggle | R5 vs R1 | RF | −0.0004 [−0.0010, +0.0002] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R5 vs R1 | XGB | +0.0002 [−0.0002, +0.0005] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R4 | LR | −0.0000 [−0.0000, −0.0000] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R4 | DT | +0.0003 [−0.0026, +0.0032] | No (0.232) | Yes (0.006) | Yes (<0.001) |
| Kaggle | R3 vs R4 | RF | +0.0002 [−0.0005, +0.0008] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R4 | XGB | −0.0002 [−0.0006, +0.0002] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R5 | LR | −0.0007 [−0.0009, −0.0005] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R5 | DT | +0.0004 [−0.0023, +0.0030] | No (0.232) | Yes (0.006) | Yes (<0.001) |
| Kaggle | R3 vs R5 | RF | −0.0001 [−0.0008, +0.0005] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Kaggle | R3 vs R5 | XGB | −0.0005 [−0.0009, +0.0000] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Framingham | R3 vs R1 | LR | −0.0026 [−0.0065, +0.0013] | No (1.000) | No (1.000) | Yes (0.025) |
| Framingham | R3 vs R1 | DT | +0.0113 [−0.0074, +0.0301] | No (1.000) | No (1.000) | No (1.000) |
| Framingham | R3 vs R1 | RF | +0.0030 [−0.0031, +0.0091] | No (1.000) | No (1.000) | No (0.217) |
| Framingham | R3 vs R1 | XGB | +0.0024 [−0.0034, +0.0082] | No (1.000) | No (1.000) | No (0.138) |
| Framingham | R4 vs R1 | LR | −0.0012 [−0.0041, +0.0018] | No (1.000) | No (0.296) | Yes (<0.001) |
| Framingham | R4 vs R1 | DT | −0.0001 [−0.0005, +0.0003] | Yes (<0.001) | Yes (<0.001) | Yes (<0.001) |
| Framingham | R4 vs R1 | RF | +0.0019 [−0.0039, +0.0077] | No (1.000) | No (1.000) | No (0.111) |
| Framingham | R4 vs R1 | XGB | −0.0007 [−0.0038, +0.0024] | No (1.000) | No (0.218) | Yes (<0.001) |
| Framingham | R5 vs R1 | LR | +0.0000 [−0.0012, +0.0012] | Yes (0.018) | Yes (<0.001) | Yes (<0.001) |
| Framingham | R5 vs R1 | DT | −0.0026 [−0.0155, +0.0103] | No (1.000) | No (1.000) | No (0.671) |
| Framingham | R5 vs R1 | RF | −0.0017 [−0.0074, +0.0040] | No (1.000) | No (1.000) | No (0.098) |
| Framingham | R5 vs R1 | XGB | −0.0017 [−0.0067, +0.0033] | No (1.000) | No (1.000) | No (0.053) |
| Framingham | R3 vs R4 | LR | −0.0014 [−0.0034, +0.0006] | No (1.000) | Yes (0.045) | Yes (<0.001) |
| Framingham | R3 vs R4 | DT | +0.0115 [−0.0073, +0.0302] | No (1.000) | No (1.000) | No (1.000) |
| Framingham | R3 vs R4 | RF | +0.0011 [−0.0047, +0.0070] | No (1.000) | No (1.000) | No (0.088) |
| Framingham | R3 vs R4 | XGB | +0.0030 [−0.0008, +0.0069] | No (1.000) | No (1.000) | Yes (0.035) |
| Framingham | R3 vs R5 | LR | −0.0026 [−0.0067, +0.0014] | No (1.000) | No (1.000) | Yes (0.032) |
| Framingham | R3 vs R5 | DT | +0.0139 [−0.0052, +0.0330] | No (1.000) | No (1.000) | No (1.000) |
| Framingham | R3 vs R5 | RF | +0.0047 [−0.0029, +0.0123] | No (1.000) | No (1.000) | No (0.611) |
| Framingham | R3 vs R5 | XGB | +0.0041 [−0.0022, +0.0104] | No (1.000) | No (1.000) | No (0.365) |
| NHANES | R3 vs R1 | LR | −0.0016 [−0.0057, +0.0026] | No (1.000) | No (1.000) | Yes (0.016) |
| NHANES | R3 vs R1 | DT | +0.0120 [−0.0098, +0.0337] | No (1.000) | No (1.000) | No (1.000) |
| NHANES | R3 vs R1 | RF | +0.0011 [−0.0072, +0.0093] | No (1.000) | No (1.000) | No (0.493) |
| NHANES | R3 vs R1 | XGB | −0.0029 [−0.0080, +0.0022] | No (1.000) | No (1.000) | No (0.171) |
| NHANES | R4 vs R1 | LR | −0.0006 [−0.0032, +0.0020] | No (1.000) | No (0.068) | Yes (<0.001) |
| NHANES | R4 vs R1 | DT | +0.0032 [−0.0137, +0.0201] | No (1.000) | No (1.000) | No (1.000) |
| NHANES | R4 vs R1 | RF | +0.0014 [−0.0067, +0.0096] | No (1.000) | No (1.000) | No (0.493) |
| NHANES | R4 vs R1 | XGB | −0.0031 [−0.0101, +0.0038] | No (1.000) | No (1.000) | No (0.501) |
| NHANES | R5 vs R1 | LR | −0.0002 [−0.0023, +0.0019] | No (0.670) | Yes (0.005) | Yes (<0.001) |
| NHANES | R5 vs R1 | DT | +0.0038 [−0.0266, +0.0342] | No (1.000) | No (1.000) | No (1.000) |
| NHANES | R5 vs R1 | RF | −0.0023 [−0.0095, +0.0050] | No (1.000) | No (1.000) | No (0.493) |
| NHANES | R5 vs R1 | XGB | +0.0000 [−0.0100, +0.0100] | No (1.000) | No (1.000) | No (0.501) |
| NHANES | R3 vs R4 | LR | −0.0010 [−0.0045, +0.0026] | No (1.000) | No (0.593) | Yes (0.002) |
| NHANES | R3 vs R4 | DT | +0.0088 [−0.0117, +0.0293] | No (1.000) | No (1.000) | No (1.000) |
| NHANES | R3 vs R4 | RF | −0.0004 [−0.0107, +0.0100] | No (1.000) | No (1.000) | No (0.501) |
| NHANES | R3 vs R4 | XGB | +0.0003 [−0.0052, +0.0057] | No (1.000) | No (1.000) | Yes (0.039) |
| NHANES | R3 vs R5 | LR | −0.0014 [−0.0058, +0.0031] | No (1.000) | No (1.000) | Yes (0.022) |
| NHANES | R3 vs R5 | DT | +0.0082 [−0.0173, +0.0336] | No (1.000) | No (1.000) | No (1.000) |
| NHANES | R3 vs R5 | RF | +0.0034 [−0.0059, +0.0126] | No (1.000) | No (1.000) | No (0.815) |
| NHANES | R3 vs R5 | XGB | −0.0029 [−0.0138, +0.0080] | No (1.000) | No (1.000) | No (0.833) |

## Table S8. Calibration

Upper part: calibration slope (ideal 1) and intercept (ideal 0), mean ± SD over 25 folds. Lower part: Murphy decomposition of the Brier score of the out-of-fold predictions (ten equal-width bins, mean over the five repeats); Brier ≈ reliability − resolution + uncertainty, where lower reliability and higher resolution are better. The decomposition is not reported for NHANES, as almost all predictions fall in the first bin at a prevalence of 2.2%.

| Dataset | Model | Representation | Slope | Intercept |
| --- | --- | --- | --- | --- |
| Kaggle | DT | R1 | 0.969 ± 0.024 | −0.000 ± 0.012 |
| Kaggle | DT | R2 | 0.983 ± 0.032 | +0.000 ± 0.008 |
| Kaggle | DT | R3 | 0.956 ± 0.025 | +0.000 ± 0.012 |
| Kaggle | LR | R1 | 1.000 ± 0.028 | +0.000 ± 0.010 |
| Kaggle | LR | R2 | 1.000 ± 0.038 | −0.000 ± 0.008 |
| Kaggle | LR | R3 | 0.999 ± 0.028 | −0.000 ± 0.010 |
| Kaggle | RF | R1 | 1.062 ± 0.030 | −0.000 ± 0.010 |
| Kaggle | RF | R2 | 0.994 ± 0.031 | +0.000 ± 0.008 |
| Kaggle | RF | R3 | 1.025 ± 0.025 | −0.000 ± 0.011 |
| Kaggle | XGB | R1 | 1.024 ± 0.023 | −0.000 ± 0.011 |
| Kaggle | XGB | R2 | 1.004 ± 0.031 | +0.000 ± 0.008 |
| Kaggle | XGB | R3 | 1.021 ± 0.024 | +0.000 ± 0.011 |
| Framingham | DT | R1 | 0.703 ± 0.150 | −0.000 ± 0.047 |
| Framingham | DT | R2 | 0.619 ± 0.270 | −0.005 ± 0.035 |
| Framingham | DT | R3 | 0.726 ± 0.189 | −0.005 ± 0.030 |
| Framingham | LR | R1 | 1.062 ± 0.154 | −0.000 ± 0.029 |
| Framingham | LR | R2 | 1.012 ± 0.143 | +0.000 ± 0.026 |
| Framingham | LR | R3 | 1.044 ± 0.150 | −0.001 ± 0.030 |
| Framingham | RF | R1 | 0.990 ± 0.151 | −0.004 ± 0.034 |
| Framingham | RF | R2 | 0.971 ± 0.176 | −0.001 ± 0.030 |
| Framingham | RF | R3 | 0.942 ± 0.135 | −0.006 ± 0.032 |
| Framingham | XGB | R1 | 0.804 ± 0.095 | +0.011 ± 0.037 |
| Framingham | XGB | R2 | 0.836 ± 0.114 | −0.000 ± 0.036 |
| Framingham | XGB | R3 | 0.804 ± 0.097 | +0.012 ± 0.035 |
| NHANES | DT | R1 | 0.570 ± 0.276 | +0.003 ± 0.039 |
| NHANES | DT | R2 | 0.631 ± 0.257 | −0.001 ± 0.028 |
| NHANES | DT | R3 | 0.600 ± 0.286 | +0.003 ± 0.033 |
| NHANES | LR | R1 | 1.095 ± 0.214 | +0.002 ± 0.032 |
| NHANES | LR | R2 | 1.009 ± 0.131 | −0.000 ± 0.022 |
| NHANES | LR | R3 | 1.014 ± 0.125 | +0.000 ± 0.034 |
| NHANES | RF | R1 | 0.898 ± 0.141 | −0.007 ± 0.046 |
| NHANES | RF | R2 | 0.663 ± 0.134 | −0.001 ± 0.030 |
| NHANES | RF | R3 | 0.889 ± 0.128 | −0.004 ± 0.035 |
| NHANES | XGB | R1 | 0.829 ± 0.091 | +0.023 ± 0.048 |
| NHANES | XGB | R2 | 0.769 ± 0.096 | −0.001 ± 0.029 |
| NHANES | XGB | R3 | 0.812 ± 0.089 | +0.022 ± 0.051 |

| Dataset | Model | Representation | Brier | Reliability | Resolution | Uncertainty |
| --- | --- | --- | --- | --- | --- | --- |
| Kaggle | DT | R1 | 0.1831 | 0.0001 | 0.0664 | 0.2500 |
| Kaggle | DT | R2 | 0.1927 | 0.0001 | 0.0569 | 0.2500 |
| Kaggle | DT | R3 | 0.1832 | 0.0002 | 0.0665 | 0.2500 |
| Kaggle | LR | R1 | 0.1870 | 0.0016 | 0.0637 | 0.2500 |
| Kaggle | LR | R2 | 0.2016 | 0.0033 | 0.0508 | 0.2500 |
| Kaggle | LR | R3 | 0.1871 | 0.0016 | 0.0636 | 0.2500 |
| Kaggle | RF | R1 | 0.1809 | 0.0002 | 0.0685 | 0.2500 |
| Kaggle | RF | R2 | 0.1922 | 0.0001 | 0.0573 | 0.2500 |
| Kaggle | RF | R3 | 0.1809 | 0.0001 | 0.0684 | 0.2500 |
| Kaggle | XGB | R1 | 0.1805 | 0.0001 | 0.0688 | 0.2500 |
| Kaggle | XGB | R2 | 0.1919 | 0.0000 | 0.0574 | 0.2500 |
| Kaggle | XGB | R3 | 0.1806 | 0.0000 | 0.0686 | 0.2500 |
| Framingham | DT | R1 | 0.1226 | 0.0011 | 0.0074 | 0.1291 |
| Framingham | DT | R2 | 0.1219 | 0.0009 | 0.0080 | 0.1291 |
| Framingham | DT | R3 | 0.1223 | 0.0013 | 0.0077 | 0.1291 |
| Framingham | LR | R1 | 0.1167 | 0.0006 | 0.0122 | 0.1291 |
| Framingham | LR | R2 | 0.1197 | 0.0001 | 0.0087 | 0.1291 |
| Framingham | LR | R3 | 0.1169 | 0.0008 | 0.0122 | 0.1291 |
| Framingham | RF | R1 | 0.1183 | 0.0003 | 0.0104 | 0.1291 |
| Framingham | RF | R2 | 0.1197 | 0.0002 | 0.0097 | 0.1291 |
| Framingham | RF | R3 | 0.1181 | 0.0002 | 0.0107 | 0.1291 |
| Framingham | XGB | R1 | 0.1192 | 0.0013 | 0.0107 | 0.1291 |
| Framingham | XGB | R2 | 0.1199 | 0.0007 | 0.0093 | 0.1291 |
| Framingham | XGB | R3 | 0.1190 | 0.0011 | 0.0108 | 0.1291 |

![**Fig. S1.** Calibration curves by decile of predicted risk (out-of-fold predictions, mean over the five repeats) for the best model on each dataset.](figures/FigureS1_calibration.png){width=100%}

## Table S9. Comparisons of the data-driven categories (R7) and the principal components (R8) with R1 and R2 (ROC-AUC)

| Dataset | Model | Comparison | Difference [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- |
| Kaggle | LR | R7 vs R2 | +0.0070 [+0.0056, +0.0084] | <0.001 |
| Kaggle | LR | R7 vs R1 | −0.0243 [−0.0264, −0.0221] | <0.001 |
| Kaggle | LR | R8 vs R2 | +0.0214 [+0.0196, +0.0231] | <0.001 |
| Kaggle | LR | R8 vs R1 | −0.0099 [−0.0111, −0.0087] | <0.001 |
| Kaggle | DT | R7 vs R2 | −0.0007 [−0.0037, +0.0023] | 1.000 |
| Kaggle | DT | R7 vs R1 | −0.0228 [−0.0255, −0.0200] | <0.001 |
| Kaggle | DT | R8 vs R2 | +0.0052 [+0.0017, +0.0087] | 0.022 |
| Kaggle | DT | R8 vs R1 | −0.0169 [−0.0194, −0.0143] | <0.001 |
| Kaggle | RF | R7 vs R2 | −0.0006 [−0.0018, +0.0007] | 1.000 |
| Kaggle | RF | R7 vs R1 | −0.0282 [−0.0301, −0.0264] | <0.001 |
| Kaggle | RF | R8 vs R2 | +0.0166 [+0.0150, +0.0182] | <0.001 |
| Kaggle | RF | R8 vs R1 | −0.0111 [−0.0123, −0.0098] | <0.001 |
| Kaggle | XGB | R7 vs R2 | −0.0004 [−0.0014, +0.0006] | 1.000 |
| Kaggle | XGB | R7 vs R1 | −0.0274 [−0.0292, −0.0256] | <0.001 |
| Kaggle | XGB | R8 vs R2 | +0.0143 [+0.0127, +0.0158] | <0.001 |
| Kaggle | XGB | R8 vs R1 | −0.0128 [−0.0140, −0.0115] | <0.001 |
| Framingham | LR | R7 vs R2 | −0.0031 [−0.0097, +0.0035] | 1.000 |
| Framingham | LR | R7 vs R1 | −0.0220 [−0.0331, −0.0108] | 0.007 |
| Framingham | LR | R8 vs R2 | +0.0064 [−0.0114, +0.0243] | 1.000 |
| Framingham | LR | R8 vs R1 | −0.0124 [−0.0247, −0.0001] | 0.589 |
| Framingham | DT | R7 vs R2 | −0.0215 [−0.0422, −0.0008] | 0.589 |
| Framingham | DT | R7 vs R1 | −0.0087 [−0.0313, +0.0138] | 1.000 |
| Framingham | DT | R8 vs R2 | −0.0254 [−0.0503, −0.0005] | 0.589 |
| Framingham | DT | R8 vs R1 | −0.0126 [−0.0400, +0.0148] | 1.000 |
| Framingham | RF | R7 vs R2 | −0.0105 [−0.0238, +0.0028] | 0.933 |
| Framingham | RF | R7 vs R1 | −0.0150 [−0.0281, −0.0019] | 0.395 |
| Framingham | RF | R8 vs R2 | −0.0096 [−0.0287, +0.0096] | 1.000 |
| Framingham | RF | R8 vs R1 | −0.0141 [−0.0277, −0.0005] | 0.589 |
| Framingham | XGB | R7 vs R2 | −0.0138 [−0.0315, +0.0039] | 0.933 |
| Framingham | XGB | R7 vs R1 | −0.0133 [−0.0292, +0.0025] | 0.902 |
| Framingham | XGB | R8 vs R2 | −0.0166 [−0.0391, +0.0059] | 0.933 |
| Framingham | XGB | R8 vs R1 | −0.0162 [−0.0351, +0.0027] | 0.902 |
| NHANES | LR | R7 vs R2 | +0.0151 [−0.0013, +0.0316] | 0.562 |
| NHANES | LR | R7 vs R1 | −0.0390 [−0.0579, −0.0202] | 0.003 |
| NHANES | LR | R8 vs R2 | +0.0522 [+0.0301, +0.0743] | <0.001 |
| NHANES | LR | R8 vs R1 | −0.0020 [−0.0093, +0.0053] | 1.000 |
| NHANES | DT | R7 vs R2 | +0.0254 [−0.0109, +0.0617] | 1.000 |
| NHANES | DT | R7 vs R1 | +0.0105 [−0.0358, +0.0568] | 1.000 |
| NHANES | DT | R8 vs R2 | +0.0112 [−0.0302, +0.0525] | 1.000 |
| NHANES | DT | R8 vs R1 | −0.0038 [−0.0444, +0.0369] | 1.000 |
| NHANES | RF | R7 vs R2 | +0.0373 [+0.0114, +0.0632] | 0.079 |
| NHANES | RF | R7 vs R1 | −0.0313 [−0.0613, −0.0013] | 0.375 |
| NHANES | RF | R8 vs R2 | +0.0721 [+0.0460, +0.0983] | <0.001 |
| NHANES | RF | R8 vs R1 | +0.0035 [−0.0141, +0.0212] | 1.000 |
| NHANES | XGB | R7 vs R2 | +0.0279 [+0.0029, +0.0530] | 0.305 |
| NHANES | XGB | R7 vs R1 | −0.0344 [−0.0595, −0.0093] | 0.102 |
| NHANES | XGB | R8 vs R2 | +0.0549 [+0.0295, +0.0803] | 0.002 |
| NHANES | XGB | R8 vs R1 | −0.0074 [−0.0271, +0.0123] | 1.000 |

R7 cut-points on the first training fold, Kaggle: ap_hi: [120.0, 140.0]; ap_lo: [80.0, 90.0]; bmi: [23.88, 26.35, 30.12]; age: [50.28, 57.36].

R7 cut-points on the first training fold, Framingham: ap_hi: [116.5, 128.0, 143.12]; ap_lo: [74.5, 82.0, 89.0]; bmi: [23.08, 25.34, 27.98]; age: [44.0, 54.0]; totChol: [215.0, 253.0]; glucose: [74.0, 83.0].

R7 cut-points on the first training fold, NHANES: ap_hi: [115.33, 125.33, 138.67]; ap_lo: [66.0, 73.33, 80.67]; bmi: [24.87, 28.18, 32.16]; age: [50.0, 62.0]; totChol: [189.0, 222.0]; hba1c: [5.4, 5.7]; hdl: [44.0, 58.0].

## Table S10. Spline logistic regression on the raw attributes (ROC-AUC)

Each continuous raw attribute is expanded into a cubic spline basis with five knots at quantiles of the training fold; binary attributes enter linearly.

| Dataset | Comparison | AUC (spline) | AUC (reference) | Difference [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- | --- |
| Kaggle | Spline LR vs LR R1 | 0.796 | 0.791 | +0.0044 [+0.0036, +0.0053] | <0.001 |
| Kaggle | Spline LR vs LR R2 | 0.796 | 0.760 | +0.0357 [+0.0335, +0.0379] | <0.001 |
| Framingham | Spline LR vs LR R1 | 0.729 | 0.730 | −0.0013 [−0.0097, +0.0072] | 0.756 |
| Framingham | Spline LR vs LR R2 | 0.729 | 0.711 | +0.0175 [+0.0049, +0.0302] | 0.017 |
| NHANES | Spline LR vs LR R1 | 0.803 | 0.798 | +0.0049 [−0.0038, +0.0135] | 0.260 |
| NHANES | Spline LR vs LR R2 | 0.803 | 0.744 | +0.0590 [+0.0348, +0.0833] | <0.001 |

## Table S11. One-hot versus ordinal encoding of the semantic categories (logistic regression, ROC-AUC)

The categories are one-hot encoded and the CSRI is kept continuous.

| Dataset | Representation | One-hot | Ordinal | One-hot − ordinal [95% CI] | One-hot − R1 [95% CI] |
| --- | --- | --- | --- | --- | --- |
| Kaggle | R2 Semantic | 0.7729 | 0.7600 | +0.0129 [+0.0122, +0.0137] | −0.0184 [−0.0207, −0.0160] |
| Kaggle | R3 Raw+Semantic | 0.7934 | 0.7906 | +0.0028 [+0.0020, +0.0036] | +0.0021 [+0.0013, +0.0029] |
| Framingham | R2 Semantic | 0.7124 | 0.7111 | +0.0013 [−0.0061, +0.0086] | −0.0176 [−0.0315, −0.0037] |
| Framingham | R3 Raw+Semantic | 0.7231 | 0.7274 | −0.0043 [−0.0082, −0.0005] | −0.0069 [−0.0134, −0.0004] |
| NHANES | R2 Semantic | 0.7450 | 0.7439 | +0.0010 [−0.0091, +0.0112] | −0.0531 [−0.0705, −0.0358] |
| NHANES | R3 Raw+Semantic | 0.7929 | 0.7965 | −0.0037 [−0.0097, +0.0023] | −0.0053 [−0.0100, −0.0005] |

## Table S12. Discrimination and calibration slope by sex and age band (out-of-fold predictions, mean over the five repeats)

| Dataset | Model | Subgroup | n (events) | AUC R1 | AUC R2 | AUC R3 | Slope R1 / R2 / R3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kaggle | DT | Age 50-59 | 34,806 (17,870) | 0.760 | 0.738 | 0.761 | 0.95 / 0.95 / 0.94 |
| Kaggle | DT | Age < 50 | 21,260 (7,715) | 0.813 | 0.796 | 0.813 | 0.99 / 1.01 / 0.97 |
| Kaggle | DT | Age >= 60 | 12,491 (8,335) | 0.710 | 0.685 | 0.712 | 0.93 / 0.87 / 0.92 |
| Kaggle | DT | Men | 23,909 (11,947) | 0.789 | 0.765 | 0.789 | 0.96 / 0.96 / 0.93 |
| Kaggle | DT | Women | 44,648 (21,973) | 0.797 | 0.775 | 0.797 | 0.98 / 0.99 / 0.97 |
| Kaggle | LR | Age 50-59 | 34,806 (17,870) | 0.762 | 0.732 | 0.761 | 0.96 / 0.94 / 0.96 |
| Kaggle | LR | Age < 50 | 21,260 (7,715) | 0.815 | 0.786 | 0.814 | 1.32 / 1.19 / 1.30 |
| Kaggle | LR | Age >= 60 | 12,491 (8,335) | 0.714 | 0.681 | 0.714 | 0.72 / 0.74 / 0.72 |
| Kaggle | LR | Men | 23,909 (11,947) | 0.787 | 0.752 | 0.787 | 1.00 / 1.02 / 1.01 |
| Kaggle | LR | Women | 44,648 (21,973) | 0.793 | 0.764 | 0.793 | 1.00 / 0.99 / 0.99 |
| Kaggle | RF | Age 50-59 | 34,806 (17,870) | 0.767 | 0.739 | 0.767 | 1.03 / 0.96 / 1.01 |
| Kaggle | RF | Age < 50 | 21,260 (7,715) | 0.824 | 0.798 | 0.823 | 1.11 / 1.02 / 1.05 |
| Kaggle | RF | Age >= 60 | 12,491 (8,335) | 0.721 | 0.686 | 0.720 | 1.02 / 0.88 / 1.02 |
| Kaggle | RF | Men | 23,909 (11,947) | 0.797 | 0.766 | 0.796 | 1.06 / 0.99 / 1.01 |
| Kaggle | RF | Women | 44,648 (21,973) | 0.803 | 0.776 | 0.802 | 1.07 / 1.00 / 1.03 |
| Kaggle | XGB | Age 50-59 | 34,806 (17,870) | 0.768 | 0.741 | 0.768 | 1.01 / 0.97 / 1.00 |
| Kaggle | XGB | Age < 50 | 21,260 (7,715) | 0.824 | 0.799 | 0.824 | 1.06 / 1.04 / 1.06 |
| Kaggle | XGB | Age >= 60 | 12,491 (8,335) | 0.724 | 0.686 | 0.723 | 1.00 / 0.88 / 1.01 |
| Kaggle | XGB | Men | 23,909 (11,947) | 0.798 | 0.768 | 0.797 | 1.02 / 0.99 / 1.01 |
| Kaggle | XGB | Women | 44,648 (21,973) | 0.803 | 0.777 | 0.803 | 1.03 / 1.01 / 1.03 |
| Framingham | DT | Age 50-59 | 1,171 (235) | 0.621 | 0.621 | 0.615 | 0.63 / 0.43 / 0.59 |
| Framingham | DT | Age < 50 | 1,965 (164) | 0.600 | 0.657 | 0.649 | 0.39 / 0.24 / 0.50 |
| Framingham | DT | Age >= 60 | 614 (172) | 0.555 | 0.582 | 0.560 | 0.39 / 0.52 / 0.35 |
| Framingham | DT | Men | 1,670 (319) | 0.668 | 0.684 | 0.676 | 0.64 / 0.57 / 0.66 |
| Framingham | DT | Women | 2,080 (252) | 0.679 | 0.676 | 0.693 | 0.66 / 0.44 / 0.68 |
| Framingham | LR | Age 50-59 | 1,171 (235) | 0.676 | 0.633 | 0.670 | 1.07 / 0.80 / 1.02 |
| Framingham | LR | Age < 50 | 1,965 (164) | 0.680 | 0.673 | 0.678 | 1.06 / 0.90 / 1.02 |
| Framingham | LR | Age >= 60 | 614 (172) | 0.618 | 0.585 | 0.613 | 0.79 / 0.84 / 0.80 |
| Framingham | LR | Men | 1,670 (319) | 0.714 | 0.695 | 0.712 | 1.12 / 1.03 / 1.09 |
| Framingham | LR | Women | 2,080 (252) | 0.727 | 0.703 | 0.723 | 0.98 / 0.95 / 0.96 |
| Framingham | RF | Age 50-59 | 1,171 (235) | 0.660 | 0.640 | 0.664 | 1.02 / 0.81 / 0.99 |
| Framingham | RF | Age < 50 | 1,965 (164) | 0.645 | 0.670 | 0.657 | 0.76 / 0.73 / 0.72 |
| Framingham | RF | Age >= 60 | 614 (172) | 0.595 | 0.600 | 0.605 | 0.77 / 0.91 / 0.80 |
| Framingham | RF | Men | 1,670 (319) | 0.695 | 0.698 | 0.702 | 0.98 / 0.99 / 0.93 |
| Framingham | RF | Women | 2,080 (252) | 0.716 | 0.695 | 0.718 | 0.92 / 0.86 / 0.88 |
| Framingham | XGB | Age 50-59 | 1,171 (235) | 0.657 | 0.648 | 0.655 | 0.83 / 0.71 / 0.81 |
| Framingham | XGB | Age < 50 | 1,965 (164) | 0.642 | 0.658 | 0.650 | 0.68 / 0.66 / 0.68 |
| Framingham | XGB | Age >= 60 | 614 (172) | 0.576 | 0.611 | 0.584 | 0.48 / 0.71 / 0.51 |
| Framingham | XGB | Men | 1,670 (319) | 0.691 | 0.702 | 0.696 | 0.77 / 0.84 / 0.78 |
| Framingham | XGB | Women | 2,080 (252) | 0.709 | 0.692 | 0.709 | 0.79 / 0.77 / 0.77 |
| NHANES | DT | Age 50-59 | 3,363 (36) | 0.604 | 0.587 | 0.599 | 0.23 / 0.08 / 0.28 |
| NHANES | DT | Age < 50 | 4,341 (30) | 0.686 | 0.660 | 0.662 | 0.49 / 0.34 / 0.42 |
| NHANES | DT | Age >= 60 | 5,490 (224) | 0.640 | 0.596 | 0.658 | 0.26 / 0.48 / 0.35 |
| NHANES | DT | Men | 6,442 (181) | 0.733 | 0.693 | 0.739 | 0.53 / 0.50 / 0.54 |
| NHANES | DT | Women | 6,752 (109) | 0.709 | 0.696 | 0.725 | 0.37 / 0.51 / 0.48 |
| NHANES | LR | Age 50-59 | 3,363 (36) | 0.696 | 0.642 | 0.683 | 1.02 / 0.63 / 0.94 |
| NHANES | LR | Age < 50 | 4,341 (30) | 0.761 | 0.738 | 0.768 | 1.22 / 0.98 / 1.19 |
| NHANES | LR | Age >= 60 | 5,490 (224) | 0.729 | 0.645 | 0.728 | 1.08 / 0.88 / 1.00 |
| NHANES | LR | Men | 6,442 (181) | 0.784 | 0.726 | 0.783 | 1.04 / 0.96 / 0.99 |
| NHANES | LR | Women | 6,752 (109) | 0.797 | 0.739 | 0.797 | 1.08 / 1.04 / 1.02 |
| NHANES | RF | Age 50-59 | 3,363 (36) | 0.723 | 0.611 | 0.727 | 0.71 / 0.21 / 0.75 |
| NHANES | RF | Age < 50 | 4,341 (30) | 0.755 | 0.696 | 0.760 | 0.81 / 0.55 / 0.81 |
| NHANES | RF | Age >= 60 | 5,490 (224) | 0.704 | 0.604 | 0.699 | 0.80 / 0.48 / 0.80 |
| NHANES | RF | Men | 6,442 (181) | 0.772 | 0.698 | 0.776 | 0.85 / 0.65 / 0.85 |
| NHANES | RF | Women | 6,752 (109) | 0.788 | 0.708 | 0.786 | 0.90 / 0.59 / 0.89 |
| NHANES | XGB | Age 50-59 | 3,363 (36) | 0.731 | 0.627 | 0.725 | 0.83 / 0.47 / 0.81 |
| NHANES | XGB | Age < 50 | 4,341 (30) | 0.742 | 0.740 | 0.735 | 0.95 / 1.01 / 0.93 |
| NHANES | XGB | Age >= 60 | 5,490 (224) | 0.708 | 0.609 | 0.708 | 0.70 / 0.51 / 0.68 |
| NHANES | XGB | Men | 6,442 (181) | 0.777 | 0.707 | 0.772 | 0.78 / 0.73 / 0.76 |
| NHANES | XGB | Women | 6,752 (109) | 0.789 | 0.723 | 0.789 | 0.86 / 0.76 / 0.85 |

## Table S13. Ablations (ROC-AUC)

Upper part: removal of each semantic group from R3 (difference = full − ablated; a positive value means that the model is worse without the group). Middle part: variants of R2, namely without the CSRI, without the three aggregate features, and with the metabolic and lifestyle scores and the CSRI replaced by the individual risk factors. Lower part: post hoc replacement of the age group of R2 by the continuous age.

| Dataset | Model | Removed group | Difference [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- |
| Kaggle | LR | BP category | −0.0001 [−0.0002, +0.0000] | 0.802 |
| Kaggle | LR | BMI category | −0.0000 [−0.0001, +0.0000] | 0.802 |
| Kaggle | LR | Age group | −0.0000 [−0.0000, +0.0000] | 1.000 |
| Kaggle | LR | Metabolic risk | −0.0000 [−0.0000, +0.0000] | 1.000 |
| Kaggle | LR | Lifestyle risk | −0.0000 [−0.0000, +0.0000] | 1.000 |
| Kaggle | LR | CSRI | −0.0000 [−0.0000, +0.0000] | 0.802 |
| Kaggle | LR | All aggregates (metab+life+CSRI) | −0.0000 [−0.0001, −0.0000] | 0.112 |
| Kaggle | XGB | BP category | −0.0000 [−0.0001, +0.0001] | 1.000 |
| Kaggle | XGB | BMI category | +0.0000 [−0.0002, +0.0003] | 1.000 |
| Kaggle | XGB | Age group | +0.0000 [−0.0001, +0.0002] | 1.000 |
| Kaggle | XGB | Metabolic risk | +0.0002 [−0.0000, +0.0004] | 0.623 |
| Kaggle | XGB | Lifestyle risk | +0.0000 [−0.0001, +0.0002] | 1.000 |
| Kaggle | XGB | CSRI | −0.0005 [−0.0009, −0.0000] | 0.288 |
| Kaggle | XGB | All aggregates (metab+life+CSRI) | −0.0002 [−0.0006, +0.0002] | 1.000 |
| Framingham | LR | BP category | −0.0004 [−0.0021, +0.0012] | 1.000 |
| Framingham | LR | BMI category | −0.0001 [−0.0014, +0.0011] | 1.000 |
| Framingham | LR | Age group | −0.0003 [−0.0030, +0.0024] | 1.000 |
| Framingham | LR | Metabolic risk | −0.0003 [−0.0012, +0.0007] | 1.000 |
| Framingham | LR | Lifestyle risk | +0.0001 [−0.0007, +0.0008] | 1.000 |
| Framingham | LR | CSRI | −0.0005 [−0.0022, +0.0011] | 1.000 |
| Framingham | LR | All aggregates (metab+life+CSRI) | −0.0014 [−0.0038, +0.0010] | 1.000 |
| NHANES | LR | BP category | −0.0005 [−0.0033, +0.0023] | 1.000 |
| NHANES | LR | BMI category | +0.0000 [−0.0032, +0.0033] | 1.000 |
| NHANES | LR | Age group | +0.0006 [−0.0018, +0.0029] | 1.000 |
| NHANES | LR | Metabolic risk | −0.0001 [−0.0034, +0.0033] | 1.000 |
| NHANES | LR | Lifestyle risk | −0.0004 [−0.0040, +0.0032] | 1.000 |
| NHANES | LR | CSRI | +0.0002 [−0.0025, +0.0030] | 1.000 |
| NHANES | LR | All aggregates (metab+life+CSRI) | −0.0011 [−0.0035, +0.0013] | 1.000 |

| Dataset | Model | Variant | AUC | Difference vs R2 [95% CI] | p (Holm) | Difference vs R1 [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kaggle | LR | R2 minus CSRI | 0.760 | +0.0000 [−0.0001, +0.0002] | 0.614 | −0.0313 [−0.0337, −0.0288] | <0.001 |
| Kaggle | LR | R2 minus aggregates | 0.753 | −0.0067 [−0.0082, −0.0053] | <0.001 | −0.0380 [−0.0403, −0.0357] | <0.001 |
| Kaggle | LR | R2 individual factors | 0.764 | +0.0043 [+0.0032, +0.0054] | <0.001 | −0.0270 [−0.0289, −0.0250] | <0.001 |
| Kaggle | XGB | R2 minus CSRI | 0.774 | +0.0002 [−0.0001, +0.0006] | 0.469 | −0.0268 [−0.0288, −0.0248] | <0.001 |
| Kaggle | XGB | R2 minus aggregates | 0.765 | −0.0095 [−0.0108, −0.0081] | <0.001 | −0.0365 [−0.0388, −0.0342] | <0.001 |
| Kaggle | XGB | R2 individual factors | 0.780 | +0.0058 [+0.0046, +0.0070] | <0.001 | −0.0212 [−0.0227, −0.0197] | <0.001 |
| Framingham | LR | R2 minus CSRI | 0.712 | +0.0004 [−0.0013, +0.0022] | 1.000 | −0.0184 [−0.0294, −0.0074] | 0.023 |
| Framingham | LR | R2 minus aggregates | 0.704 | −0.0069 [−0.0171, +0.0032] | 1.000 | −0.0258 [−0.0403, −0.0113] | 0.014 |
| Framingham | LR | R2 individual factors | 0.711 | −0.0003 [−0.0074, +0.0069] | 1.000 | −0.0191 [−0.0313, −0.0069] | 0.037 |
| Framingham | XGB | R2 minus CSRI | 0.711 | −0.0003 [−0.0085, +0.0079] | 1.000 | +0.0002 [−0.0162, +0.0166] | 1.000 |
| Framingham | XGB | R2 minus aggregates | 0.702 | −0.0085 [−0.0208, +0.0037] | 1.000 | −0.0081 [−0.0298, +0.0136] | 1.000 |
| Framingham | XGB | R2 individual factors | 0.711 | +0.0002 [−0.0086, +0.0091] | 1.000 | +0.0007 [−0.0161, +0.0175] | 1.000 |
| NHANES | LR | R2 minus CSRI | 0.744 | +0.0001 [−0.0016, +0.0018] | 1.000 | −0.0541 [−0.0758, −0.0324] | <0.001 |
| NHANES | LR | R2 minus aggregates | 0.723 | −0.0208 [−0.0362, −0.0054] | 0.061 | −0.0750 [−0.0968, −0.0532] | <0.001 |
| NHANES | LR | R2 individual factors | 0.743 | −0.0008 [−0.0072, +0.0056] | 1.000 | −0.0550 [−0.0765, −0.0335] | <0.001 |
| NHANES | XGB | R2 minus CSRI | 0.733 | +0.0054 [−0.0032, +0.0140] | 1.000 | −0.0570 [−0.0819, −0.0320] | <0.001 |
| NHANES | XGB | R2 minus aggregates | 0.716 | −0.0111 [−0.0301, +0.0079] | 1.000 | −0.0734 [−0.0985, −0.0484] | <0.001 |
| NHANES | XGB | R2 individual factors | 0.732 | +0.0043 [−0.0108, +0.0194] | 1.000 | −0.0581 [−0.0873, −0.0289] | 0.003 |

| Dataset | Model | Comparison | AUC | Reference | Difference [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- | --- | --- |
| Kaggle | LR | R2 (continuous age) vs R2 | 0.761 | 0.760 | +0.0011 [+0.0004, +0.0019] | 0.004 |
| Kaggle | LR | R2 (continuous age) vs R1 | 0.761 | 0.791 | −0.0302 [−0.0323, −0.0280] | <0.001 |
| Kaggle | XGB | R2 (continuous age) vs R2 | 0.779 | 0.774 | +0.0045 [+0.0038, +0.0052] | <0.001 |
| Kaggle | XGB | R2 (continuous age) vs R1 | 0.779 | 0.801 | −0.0225 [−0.0243, −0.0207] | <0.001 |
| Framingham | LR | R2 (continuous age) vs R2 | 0.719 | 0.711 | +0.0075 [+0.0016, +0.0134] | 0.057 |
| Framingham | LR | R2 (continuous age) vs R1 | 0.719 | 0.730 | −0.0114 [−0.0202, −0.0025] | 0.057 |
| Framingham | XGB | R2 (continuous age) vs R2 | 0.710 | 0.711 | −0.0009 [−0.0128, +0.0109] | 1.000 |
| Framingham | XGB | R2 (continuous age) vs R1 | 0.710 | 0.711 | −0.0005 [−0.0162, +0.0153] | 1.000 |
| NHANES | LR | R2 (continuous age) vs R2 | 0.788 | 0.744 | +0.0439 [+0.0267, +0.0612] | <0.001 |
| NHANES | LR | R2 (continuous age) vs R1 | 0.788 | 0.798 | −0.0103 [−0.0222, +0.0017] | 0.088 |
| NHANES | XGB | R2 (continuous age) vs R2 | 0.768 | 0.727 | +0.0401 [+0.0211, +0.0591] | <0.001 |
| NHANES | XGB | R2 (continuous age) vs R1 | 0.768 | 0.790 | −0.0222 [−0.0387, −0.0058] | 0.020 |

## Table S14. Learning curve on the Kaggle data (ROC-AUC, mean ± SD over 25 folds)

| Model | Training records | R1 | R2 | R3 |
| --- | --- | --- | --- | --- |
| DT | 548 (1%) | 0.758 ± 0.011 | 0.752 ± 0.008 | 0.761 ± 0.012 |
| DT | 2,742 (5%) | 0.778 ± 0.006 | 0.763 ± 0.005 | 0.778 ± 0.005 |
| DT | 5,484 (10%) | 0.783 ± 0.004 | 0.766 ± 0.005 | 0.783 ± 0.004 |
| DT | 13,711 (25%) | 0.789 ± 0.004 | 0.769 ± 0.005 | 0.789 ± 0.004 |
| DT | 27,422 (50%) | 0.792 ± 0.004 | 0.771 ± 0.005 | 0.792 ± 0.004 |
| DT | 54,845 (100%) | 0.794 ± 0.004 | 0.772 ± 0.005 | 0.793 ± 0.004 |
| LR | 548 (1%) | 0.783 ± 0.004 | 0.754 ± 0.006 | 0.780 ± 0.004 |
| LR | 2,742 (5%) | 0.789 ± 0.004 | 0.757 ± 0.005 | 0.788 ± 0.004 |
| LR | 5,484 (10%) | 0.790 ± 0.004 | 0.758 ± 0.005 | 0.789 ± 0.004 |
| LR | 13,711 (25%) | 0.791 ± 0.004 | 0.759 ± 0.005 | 0.790 ± 0.004 |
| LR | 27,422 (50%) | 0.791 ± 0.004 | 0.760 ± 0.005 | 0.790 ± 0.004 |
| LR | 54,845 (100%) | 0.791 ± 0.004 | 0.760 ± 0.005 | 0.791 ± 0.004 |
| XGB | 548 (1%) | 0.773 ± 0.006 | 0.758 ± 0.005 | 0.772 ± 0.005 |
| XGB | 2,742 (5%) | 0.793 ± 0.004 | 0.768 ± 0.006 | 0.792 ± 0.004 |
| XGB | 5,484 (10%) | 0.797 ± 0.004 | 0.771 ± 0.005 | 0.796 ± 0.004 |
| XGB | 13,711 (25%) | 0.799 ± 0.004 | 0.773 ± 0.005 | 0.799 ± 0.004 |
| XGB | 27,422 (50%) | 0.801 ± 0.003 | 0.774 ± 0.005 | 0.800 ± 0.004 |
| XGB | 54,845 (100%) | 0.801 ± 0.003 | 0.774 ± 0.005 | 0.801 ± 0.004 |

## Table S15. SHAP explanations: full compactness and stability measures and share of attribution by concept

k80/p: features needed for 80% of the attribution relative to the number of features; top-1 and top-3: agreement on the most important feature and overlap of the three most important features across the five explanations of the same patient. Shares are means ± SD over the 25 folds (%).

| Dataset (model) | Representation | Features | k80 | k80/p | Concepts for 80% | Global τ | Local τ | Top-1 agreement | Top-3 overlap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Kaggle (XGBoost) | R1 | 11 | 4.00 ± 0.00 | 0.36 | 3.00 | 0.97 | 0.86 | 0.98 | 0.95 |
| Kaggle (XGBoost) | R2 | 7 | 3.00 ± 0.00 | 0.43 | 3.00 | 1.00 | 0.91 | 0.97 | 0.95 |
| Kaggle (XGBoost) | R3 | 17 | 5.00 ± 0.00 | 0.29 | 3.80 | 0.88 | 0.79 | 0.97 | 0.92 |
| Framingham (LR) | R1 | 14 | 5.68 ± 0.56 | 0.41 | 4.00 | 0.80 | 0.76 | 0.86 | 0.88 |
| Framingham (LR) | R2 | 7 | 3.96 ± 0.20 | 0.57 | 3.96 | 0.65 | 0.63 | 0.75 | 0.83 |
| Framingham (LR) | R3 | 20 | 8.04 ± 0.79 | 0.40 | 4.36 | 0.67 | 0.67 | 0.78 | 0.80 |
| NHANES (LR) | R1 | 12 | 5.44 ± 0.51 | 0.45 | 3.96 | 0.82 | 0.79 | 0.88 | 0.87 |
| NHANES (LR) | R2 | 7 | 4.00 ± 0.00 | 0.57 | 4.00 | 0.92 | 0.84 | 0.80 | 0.88 |
| NHANES (LR) | R3 | 18 | 8.08 ± 0.57 | 0.45 | 4.20 | 0.73 | 0.72 | 0.87 | 0.83 |

| Dataset | Concept | R1 | R2 | R3 |
| --- | --- | --- | --- | --- |
| Kaggle | Age | 16.4 ± 0.4 | 11.5 ± 0.4 | 12.3 ± 0.4 |
| Kaggle | Blood pressure | 54.3 ± 0.6 | 51.8 ± 1.2 | 53.0 ± 0.7 |
| Kaggle | Body composition | 7.6 ± 0.4 | 1.9 ± 0.4 | 4.0 ± 0.3 |
| Kaggle | Composite (CSRI) | – | 21.9 ± 1.2 | 10.2 ± 0.6 |
| Kaggle | Lifestyle | 6.2 ± 0.3 | 2.8 ± 0.3 | 6.0 ± 0.3 |
| Kaggle | Metabolic | 14.8 ± 0.5 | 9.3 ± 0.3 | 14.1 ± 0.5 |
| Kaggle | Sex | 0.7 ± 0.2 | 0.8 ± 0.1 | 0.4 ± 0.1 |
| Framingham | Age | 28.6 ± 1.5 | 26.9 ± 7.9 | 27.3 ± 2.4 |
| Framingham | Blood pressure | 24.1 ± 1.8 | 10.4 ± 3.4 | 23.7 ± 2.3 |
| Framingham | Body composition | 2.0 ± 1.0 | 4.6 ± 4.1 | 2.2 ± 1.9 |
| Framingham | Composite (CSRI) | – | 26.6 ± 7.2 | 6.0 ± 1.3 |
| Framingham | Lifestyle | 14.8 ± 1.9 | 4.8 ± 3.7 | 13.0 ± 2.2 |
| Framingham | Metabolic | 11.7 ± 1.8 | 6.3 ± 2.8 | 10.6 ± 1.8 |
| Framingham | Other clinical | 1.8 ± 0.9 | – | 1.6 ± 0.8 |
| Framingham | Sex | 17.1 ± 2.1 | 20.3 ± 3.7 | 15.6 ± 2.0 |
| NHANES | Age | 30.0 ± 1.6 | 34.5 ± 2.7 | 33.0 ± 2.8 |
| NHANES | Blood pressure | 29.9 ± 3.1 | 13.3 ± 2.6 | 25.6 ± 3.3 |
| NHANES | Body composition | 3.3 ± 1.2 | 7.7 ± 1.1 | 7.2 ± 2.2 |
| NHANES | Composite (CSRI) | – | 18.6 ± 1.2 | 1.9 ± 1.6 |
| NHANES | Lifestyle | 14.0 ± 1.3 | 6.5 ± 1.2 | 12.2 ± 1.3 |
| NHANES | Metabolic | 8.1 ± 1.4 | 2.2 ± 1.3 | 8.1 ± 1.6 |
| NHANES | Sex | 14.8 ± 1.3 | 17.2 ± 1.7 | 12.0 ± 1.2 |

## Table S16. Concept-based integer point score and pooled cohort equations (ROC-AUC)

Upper part: performance over 25 folds (construction in Supplementary Methods M6 and M7). Lower part: points of a score fitted on all records, shown for illustration only and not intended for clinical use.

| Dataset | Comparison | AUC | AUC (reference) | Difference [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- | --- |
| Kaggle | Point score vs LR R1 | 0.773 | 0.791 | −0.0183 [−0.0203, −0.0162] | <0.001 |
| Kaggle | Point score vs LR R2 | 0.773 | 0.760 | +0.0130 [+0.0110, +0.0150] | <0.001 |
| Kaggle | Point score vs LR on concept indicators | 0.773 | 0.778 | −0.0045 [−0.0058, −0.0033] | <0.001 |
| Kaggle | Point score vs spline LR | 0.773 | 0.796 | −0.0227 [−0.0244, −0.0211] | <0.001 |
| Framingham | Point score vs LR R1 | 0.711 | 0.730 | −0.0188 [−0.0322, −0.0055] | 0.030 |
| Framingham | Point score vs LR R2 | 0.711 | 0.711 | −0.0000 [−0.0073, +0.0072] | 0.999 |
| Framingham | Point score vs LR on concept indicators | 0.711 | 0.714 | −0.0028 [−0.0068, +0.0012] | 0.318 |
| Framingham | Point score vs spline LR | 0.711 | 0.729 | −0.0176 [−0.0325, −0.0026] | 0.069 |
| NHANES | Point score vs LR R1 | 0.742 | 0.798 | −0.0560 [−0.0771, −0.0349] | <0.001 |
| NHANES | Point score vs LR R2 | 0.742 | 0.744 | −0.0018 [−0.0178, +0.0141] | 0.815 |
| NHANES | Point score vs LR on concept indicators | 0.742 | 0.745 | −0.0026 [−0.0081, +0.0028] | 0.661 |
| NHANES | Point score vs spline LR | 0.742 | 0.803 | −0.0609 [−0.0841, −0.0376] | <0.001 |
| NHANES | PCE (recalibrated) vs LR R1 | 0.793 | 0.798 | −0.0050 [−0.0226, +0.0127] | 0.568 |
| NHANES | PCE (recalibrated) vs LR R2 | 0.793 | 0.744 | +0.0492 [+0.0229, +0.0756] | 0.002 |
| NHANES | PCE (recalibrated) vs Point score | 0.793 | 0.742 | +0.0511 [+0.0273, +0.0748] | <0.001 |
| NHANES | PCE (recalibrated) vs spline LR | 0.793 | 0.803 | −0.0098 [−0.0277, +0.0081] | 0.540 |

| Item | Kaggle points | Framingham points | NHANES points |
| --- | --- | --- | --- |
| Sex: male | +0 | +2 | +2 |
| BP: elevated | +1 | +1 | +1 |
| BP: stage 1 | +1 | +0 | +2 |
| BP: stage 2 | +5 | +3 | +4 |
| BMI: underweight | −1 | +1 | +0 |
| BMI: overweight | +0 | +0 | +0 |
| BMI: obese | +1 | +1 | +0 |
| Age: 45-54 | +1 | +3 | +0 |
| Age: >=55 | +2 | +5 | +5 |
| Cholesterol: above normal | +1 | – | – |
| Cholesterol: well above normal | +3 | – | – |
| Glucose: above normal | +0 | – | – |
| Glucose: well above normal | −1 | – | – |
| Smoker | +0 | +1 | +3 |
| Alcohol intake | −1 | – | – |
| Physically inactive | +1 | – | – |
| Cholesterol: 200-239 | – | +1 | +0 |
| Cholesterol: >=240 | – | +1 | +0 |
| Glucose: 100-125 | – | +0 | – |
| Glucose: >=126 | – | +4 | – |
| Heavy smoker (>=20/day) | – | +1 | +0 |
| Glycemia: HbA1c 5.7-6.4 | – | – | +1 |
| Glycemia: diabetes | – | – | +2 |
| Low HDL | – | – | +0 |

Reference levels: female sex, normal blood pressure, normal BMI, age < 45 years, normal cholesterol and glycemia, non-smoker and, on the Kaggle data, no alcohol intake and physically active.

## Table S17. Transportability: external and internal ROC-AUC of every source–target pair

External AUC: model trained on the full source dataset and evaluated on the full target dataset. Internal AUC: 5-fold cross-validation within the target dataset with the same features. Transport loss = internal − external. Feature sets in Supplementary Methods M8.

| Source → target | Model | Set | Features | External AUC | Internal AUC | Transport loss |
| --- | --- | --- | --- | --- | --- | --- |
| NHANES → Framingham | LR | T1 | 10 | 0.720 | 0.730 | +0.010 |
| NHANES → Framingham | LR | T2 | 9 | 0.711 | 0.714 | +0.003 |
| NHANES → Framingham | LR | T3 | 9 | 0.711 | 0.712 | +0.001 |
| NHANES → Framingham | XGB | T1 | 10 | 0.676 | 0.703 | +0.028 |
| NHANES → Framingham | XGB | T2 | 9 | 0.687 | 0.711 | +0.024 |
| NHANES → Framingham | XGB | T3 | 9 | 0.689 | 0.710 | +0.022 |
| Framingham → NHANES | LR | T1 | 10 | 0.793 | 0.794 | +0.001 |
| Framingham → NHANES | LR | T2 | 9 | 0.751 | 0.753 | +0.001 |
| Framingham → NHANES | LR | T3 | 9 | 0.753 | 0.752 | −0.001 |
| Framingham → NHANES | XGB | T1 | 10 | 0.772 | 0.789 | +0.017 |
| Framingham → NHANES | XGB | T2 | 9 | 0.732 | 0.740 | +0.007 |
| Framingham → NHANES | XGB | T3 | 9 | 0.725 | 0.738 | +0.013 |
| Kaggle → NHANES | LR | T1 | 6 | 0.721 | 0.789 | +0.069 |
| Kaggle → NHANES | LR | T2 | 5 | 0.677 | 0.737 | +0.060 |
| Kaggle → NHANES | LR | T3 | 7 | 0.657 | 0.740 | +0.083 |
| Kaggle → NHANES | XGB | T1 | 6 | 0.707 | 0.772 | +0.065 |
| Kaggle → NHANES | XGB | T2 | 5 | 0.679 | 0.730 | +0.051 |
| Kaggle → NHANES | XGB | T3 | 7 | 0.645 | 0.725 | +0.081 |
| NHANES → Kaggle | LR | T1 | 6 | 0.680 | 0.782 | +0.101 |
| NHANES → Kaggle | LR | T2 | 5 | 0.675 | 0.753 | +0.078 |
| NHANES → Kaggle | LR | T3 | 7 | 0.679 | 0.763 | +0.084 |
| NHANES → Kaggle | XGB | T1 | 6 | 0.669 | 0.790 | +0.121 |
| NHANES → Kaggle | XGB | T2 | 5 | 0.672 | 0.765 | +0.093 |
| NHANES → Kaggle | XGB | T3 | 7 | 0.685 | 0.778 | +0.093 |
| Kaggle → Framingham | LR | T1 | 6 | 0.686 | 0.727 | +0.041 |
| Kaggle → Framingham | LR | T2 | 5 | 0.666 | 0.705 | +0.039 |
| Kaggle → Framingham | LR | T3 | 7 | 0.661 | 0.708 | +0.047 |
| Kaggle → Framingham | XGB | T1 | 6 | 0.675 | 0.703 | +0.028 |
| Kaggle → Framingham | XGB | T2 | 5 | 0.673 | 0.700 | +0.028 |
| Kaggle → Framingham | XGB | T3 | 7 | 0.649 | 0.709 | +0.060 |
| Framingham → Kaggle | LR | T1 | 6 | 0.706 | 0.782 | +0.075 |
| Framingham → Kaggle | LR | T2 | 5 | 0.690 | 0.753 | +0.063 |
| Framingham → Kaggle | LR | T3 | 7 | 0.695 | 0.763 | +0.069 |
| Framingham → Kaggle | XGB | T1 | 6 | 0.695 | 0.790 | +0.095 |
| Framingham → Kaggle | XGB | T2 | 5 | 0.692 | 0.765 | +0.073 |
| Framingham → Kaggle | XGB | T3 | 7 | 0.720 | 0.778 | +0.058 |

| Source → target | Model | Comparison | Difference in external AUC [95% bootstrap CI] | Difference in transport loss |
| --- | --- | --- | --- | --- |
| NHANES → Framingham | LR | T2 vs T1 | −0.0087 [−0.0197, +0.0014] | −0.0072 |
| NHANES → Framingham | LR | T3 vs T1 | −0.0088 [−0.0203, +0.0015] | −0.0091 |
| NHANES → Framingham | LR | T3 vs T2 | −0.0002 [−0.0017, +0.0015] | −0.0019 |
| NHANES → Framingham | XGB | T2 vs T1 | +0.0114 [−0.0056, +0.0278] | −0.0035 |
| NHANES → Framingham | XGB | T3 vs T1 | +0.0130 [−0.0045, +0.0299] | −0.0058 |
| NHANES → Framingham | XGB | T3 vs T2 | +0.0016 [−0.0010, +0.0045] | −0.0024 |
| Framingham → NHANES | LR | T2 vs T1 | −0.0419 [−0.0567, −0.0269] | +0.0005 |
| Framingham → NHANES | LR | T3 vs T1 | −0.0404 [−0.0560, −0.0253] | −0.0021 |
| Framingham → NHANES | LR | T3 vs T2 | +0.0016 [−0.0048, +0.0071] | −0.0026 |
| Framingham → NHANES | XGB | T2 vs T1 | −0.0394 [−0.0587, −0.0190] | −0.0098 |
| Framingham → NHANES | XGB | T3 vs T1 | −0.0471 [−0.0680, −0.0264] | −0.0036 |
| Framingham → NHANES | XGB | T3 vs T2 | −0.0077 [−0.0144, −0.0006] | +0.0062 |
| Kaggle → NHANES | LR | T2 vs T1 | −0.0434 [−0.0580, −0.0279] | −0.0088 |
| Kaggle → NHANES | LR | T3 vs T1 | −0.0638 [−0.0821, −0.0444] | +0.0147 |
| Kaggle → NHANES | LR | T3 vs T2 | −0.0203 [−0.0321, −0.0076] | +0.0235 |
| Kaggle → NHANES | XGB | T2 vs T1 | −0.0279 [−0.0427, −0.0139] | −0.0142 |
| Kaggle → NHANES | XGB | T3 vs T1 | −0.0627 [−0.0812, −0.0427] | +0.0157 |
| Kaggle → NHANES | XGB | T3 vs T2 | −0.0348 [−0.0482, −0.0191] | +0.0299 |
| NHANES → Kaggle | LR | T2 vs T1 | −0.0054 [−0.0077, −0.0033] | −0.0233 |
| NHANES → Kaggle | LR | T3 vs T1 | −0.0011 [−0.0034, +0.0010] | −0.0172 |
| NHANES → Kaggle | LR | T3 vs T2 | +0.0043 [+0.0035, +0.0051] | +0.0061 |
| NHANES → Kaggle | XGB | T2 vs T1 | +0.0032 [+0.0004, +0.0063] | −0.0285 |
| NHANES → Kaggle | XGB | T3 vs T1 | +0.0159 [+0.0128, +0.0189] | −0.0279 |
| NHANES → Kaggle | XGB | T3 vs T2 | +0.0127 [+0.0115, +0.0139] | +0.0006 |
| Kaggle → Framingham | LR | T2 vs T1 | −0.0193 [−0.0294, −0.0093] | −0.0020 |
| Kaggle → Framingham | LR | T3 vs T1 | −0.0250 [−0.0368, −0.0128] | +0.0062 |
| Kaggle → Framingham | LR | T3 vs T2 | −0.0057 [−0.0140, +0.0019] | +0.0083 |
| Kaggle → Framingham | XGB | T2 vs T1 | −0.0020 [−0.0129, +0.0092] | −0.0008 |
| Kaggle → Framingham | XGB | T3 vs T1 | −0.0257 [−0.0406, −0.0116] | +0.0321 |
| Kaggle → Framingham | XGB | T3 vs T2 | −0.0237 [−0.0362, −0.0126] | +0.0328 |
| Framingham → Kaggle | LR | T2 vs T1 | −0.0166 [−0.0184, −0.0148] | −0.0122 |
| Framingham → Kaggle | LR | T3 vs T1 | −0.0118 [−0.0140, −0.0097] | −0.0065 |
| Framingham → Kaggle | LR | T3 vs T2 | +0.0048 [+0.0034, +0.0062] | +0.0056 |
| Framingham → Kaggle | XGB | T2 vs T1 | −0.0031 [−0.0056, −0.0006] | −0.0221 |
| Framingham → Kaggle | XGB | T3 vs T1 | +0.0257 [+0.0229, +0.0285] | −0.0376 |
| Framingham → Kaggle | XGB | T3 vs T2 | +0.0288 [+0.0267, +0.0307] | −0.0156 |

## Table S18. Loss of ROC-AUC under measurement error in the test data

Gaussian error at three levels is added to the continuous variables of the validation folds and the semantic features are recomputed from the noisy values (Supplementary Methods M10). Loss = clean AUC − noisy AUC, mean over folds and draws; the comparison gives the difference between the losses of R2 and R1 with its 95% interval (a negative value means that R2 loses less).

| Dataset | Model | Level | Loss R1 | Loss R2 | Loss R3 | R2 − R1 [95% CI] |
| --- | --- | --- | --- | --- | --- | --- |
| Kaggle | LR | low | 0.0022 | 0.0085 | 0.0025 | +0.0064 [+0.0056, +0.0072] |
| Kaggle | LR | moderate | 0.0084 | 0.0099 | 0.0086 | +0.0015 [+0.0008, +0.0022] |
| Kaggle | LR | high | 0.0296 | 0.0246 | 0.0299 | −0.0050 [−0.0062, −0.0037] |
| Kaggle | XGB | low | 0.0047 | 0.0078 | 0.0047 | +0.0031 [+0.0022, +0.0041] |
| Kaggle | XGB | moderate | 0.0090 | 0.0087 | 0.0087 | −0.0003 [−0.0012, +0.0005] |
| Kaggle | XGB | high | 0.0313 | 0.0247 | 0.0307 | −0.0066 [−0.0076, −0.0056] |
| Framingham | LR | low | 0.0002 | −0.0015 | 0.0001 | −0.0017 [−0.0064, +0.0030] |
| Framingham | LR | moderate | 0.0013 | 0.0005 | 0.0010 | −0.0008 [−0.0051, +0.0034] |
| Framingham | LR | high | 0.0033 | 0.0037 | 0.0023 | +0.0004 [−0.0031, +0.0038] |
| Framingham | XGB | low | −0.0027 | 0.0021 | −0.0023 | +0.0048 [−0.0014, +0.0110] |
| Framingham | XGB | moderate | −0.0019 | 0.0066 | −0.0017 | +0.0085 [+0.0025, +0.0144] |
| Framingham | XGB | high | 0.0005 | 0.0135 | 0.0029 | +0.0130 [+0.0039, +0.0222] |
| NHANES | LR | low | 0.0003 | −0.0017 | 0.0003 | −0.0021 [−0.0066, +0.0025] |
| NHANES | LR | moderate | 0.0011 | −0.0002 | 0.0007 | −0.0013 [−0.0069, +0.0044] |
| NHANES | LR | high | 0.0042 | 0.0132 | 0.0038 | +0.0089 [+0.0028, +0.0150] |
| NHANES | XGB | low | 0.0007 | −0.0067 | −0.0008 | −0.0074 [−0.0163, +0.0016] |
| NHANES | XGB | moderate | 0.0003 | −0.0057 | −0.0007 | −0.0060 [−0.0190, +0.0069] |
| NHANES | XGB | high | 0.0122 | 0.0035 | 0.0090 | −0.0086 [−0.0184, +0.0011] |

## Table S19. Other robustness checks (ROC-AUC)

Upper part: Framingham data with R2 plus the raw variables that no concept summarizes (blood-pressure medication, diabetes, prevalent hypertension, prevalent stroke and heart rate; R2+). Middle part: Framingham data with median and mode imputation fitted inside each training fold instead of the complete-case analysis. Lower part: XGBoost on the Kaggle data with a larger tuning budget (24 configurations and an inner subsample of 30,000 records, five folds of the first repeat).

| Analysis | Model | Comparison | AUC | Reference | Difference [95% CI] | p (Holm) |
| --- | --- | --- | --- | --- | --- | --- |
| R2+ | LR | R2+ vs R1 | 0.7180 | 0.7300 | −0.0119 [−0.0218, −0.0020] | 0.082 |
| R2+ | LR | R2+ vs R2 | 0.7180 | 0.7111 | +0.0069 [−0.0002, +0.0140] | 0.220 |
| R2+ | DT | R2+ vs R1 | 0.6878 | 0.6823 | +0.0055 [−0.0183, +0.0293] | 1.000 |
| R2+ | DT | R2+ vs R2 | 0.6878 | 0.6951 | −0.0073 [−0.0249, +0.0104] | 1.000 |
| R2+ | RF | R2+ vs R1 | 0.7123 | 0.7164 | −0.0041 [−0.0197, +0.0115] | 1.000 |
| R2+ | RF | R2+ vs R2 | 0.7123 | 0.7119 | +0.0004 [−0.0064, +0.0073] | 1.000 |
| R2+ | XGB | R2+ vs R1 | 0.7078 | 0.7105 | −0.0027 [−0.0222, +0.0168] | 1.000 |
| R2+ | XGB | R2+ vs R2 | 0.7078 | 0.7110 | −0.0032 [−0.0114, +0.0051] | 1.000 |
| Imputation (n = 4,239) | LR | R2 vs R1 | 0.7064 | 0.7256 | −0.0193 [−0.0293, −0.0092] | 0.002 |
| Imputation (n = 4,239) | LR | R3 vs R1 | 0.7237 | 0.7256 | −0.0020 [−0.0044, +0.0004] | 0.421 |
| Imputation (n = 4,239) | DT | R2 vs R1 | 0.6849 | 0.6890 | −0.0041 [−0.0284, +0.0202] | 1.000 |
| Imputation (n = 4,239) | DT | R3 vs R1 | 0.6910 | 0.6890 | +0.0020 [−0.0125, +0.0164] | 1.000 |
| Imputation (n = 4,239) | RF | R2 vs R1 | 0.7067 | 0.7097 | −0.0030 [−0.0170, +0.0110] | 1.000 |
| Imputation (n = 4,239) | RF | R3 vs R1 | 0.7126 | 0.7097 | +0.0029 [−0.0054, +0.0111] | 1.000 |
| Imputation (n = 4,239) | XGB | R2 vs R1 | 0.7050 | 0.7071 | −0.0021 [−0.0196, +0.0154] | 1.000 |
| Imputation (n = 4,239) | XGB | R3 vs R1 | 0.7081 | 0.7071 | +0.0010 [−0.0039, +0.0058] | 1.000 |

| Quantity (Kaggle, XGBoost) | Standard budget | Larger budget | Change |
| --- | --- | --- | --- |
| AUC R1 | 0.8011 | 0.8014 | +0.0004 |
| AUC R2 | 0.7740 | 0.7741 | +0.0001 |
| AUC R3 | 0.8009 | 0.8015 | +0.0006 |
| R2 − R1 | −0.0270 | −0.0273 | |
| R3 − R1 | −0.0002 | +0.0000 | |

![**Fig. S2.** Exploratory decision curve analysis on the Framingham data (logistic regression, out-of-fold predictions, mean net benefit over the five repeats).](figures/FigureS2_decision_curve.png){width=90%}
