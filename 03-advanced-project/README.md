# Calibrated, Cost-Sensitive Early Diabetes Screening

**Level:** Advanced (primary research project) | **Domain:** Healthcare, early disease detection | **Dataset:** Pima Indians Diabetes (768 patients, 34.9% positive)

- Notebook: [`notebooks/diabetes_screening.ipynb`](notebooks/diabetes_screening.ipynb) (fully executed, runs in about 2 minutes)
- Thesis report: [`report/Thesis_Report.docx`](report/Thesis_Report.docx)
- Viva preparation: [`VIVA_NOTES.md`](VIVA_NOTES.md)

## The problem
A screening tool must (1) handle unreliable measurements, (2) give trustworthy probabilities, and (3) use a decision threshold that reflects the fact that **missing a diabetic patient costs more than an unnecessary follow-up test**. Most work on this dataset reports accuracy at the default 0.5 threshold and ignores all three.

## Research questions and answers
| RQ | Question | Answer |
|---|---|---|
| RQ1 | Does cleaning the hidden zeros and engineering features help? | Cleaning gave a small, consistent but **not statistically significant** AUC gain (+0.006 to +0.012). The engineered features gave **no extra benefit** (negative result). |
| RQ2 | Which model is best? | **Logistic Regression** (CV AUC 0.842) is statistically tied with ensembles, SVM, k-NN and random forest, so the simplest was chosen. It beats a glucose-only model (p = 0.002) and an MLP (p = 0.011). |
| RQ3 | Do calibration and a cost-based threshold help? | Calibration changed little for logistic regression. The **cost-based threshold had a very large effect** (see below). |
| RQ4 | What drives predictions? | **Glucose dominates** (test AUC drops 0.164 when shuffled), then pregnancies and BMI. Consistent with clinical knowledge. |

## Key result (untouched test set, 154 patients, 54 with diabetes)
| Decision rule | Threshold | Sensitivity | Specificity | Missed (FN) | False alarms (FP) | Cost (5 FN + FP) |
|---|---|---|---|---|---|---|
| Default | 0.50 | 48.1% | 82% | 28 | 18 | 158 |
| F1 / Youden | 0.40 | 64.8% | 78% | 19 | 22 | 117 |
| **Cost-optimal 5:1** | **0.14** | **98.1%** | 51% | **1** | 49 | **54** |

Test ROC-AUC 0.812 (95% bootstrap interval 0.739 to 0.872). The 5:1 cost ratio is an assumption; a sensitivity analysis over 1:1 to 20:1 is in the notebook and report.

## Method summary
1. **Data audit:** zeros in Insulin (48.7%), SkinThickness (29.6%), BloodPressure, BMI and Glucose are hidden missing values.
2. **Leakage-free pipeline:** imputation, scaling and feature building are inside each cross-validation fold.
3. **Protocol:** 80/20 stratified split; repeated stratified 5-fold CV (3 repeats) on the training set; test set untouched until the end.
4. **Ablation:** raw vs clean vs clean + indicators vs engineered features.
5. **Model comparison:** 8 models + 2 references, Nadeau-Bengio corrected paired t-test.
6. **Nested CV tuning:** tuning did not help (0.8423 vs 0.8440), so the default model is kept.
7. **Calibration** (Platt) and **cost-based threshold**, compared with the theoretical value 1/(1+5) = 0.167 (empirical 0.14).
8. **Interpretation:** permutation importance, partial dependence, error analysis.

## Novelty (stated honestly)
The individual techniques are standard. The contribution is a **single leakage-free, statistically careful evaluation** that quantifies each step and turns the model into a screening **decision rule with explicit cost assumptions and a sensitivity analysis**. No claim of state-of-the-art accuracy is made, and negative results are reported.

## Limitations
One small population (adult Pima women), no external validation, small test set (wide intervals), an assumed cost ratio, simple median imputation, no multiple-comparison correction. Not a medical device.

## Folder contents
```
03-advanced-project/
├── data/diabetes.csv
├── notebooks/diabetes_screening.ipynb
├── figures/            fig01 to fig09 (saved by the notebook)
├── report/Thesis_Report.docx
├── README.md
└── VIVA_NOTES.md
```
Run the notebook from inside `notebooks/` so the relative paths work.
