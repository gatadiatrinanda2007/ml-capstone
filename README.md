# Machine Learning Capstone

Individual capstone project for the Machine Learning course. The repository contains the three required project levels, the laboratory exercises, and the thesis report.

| Folder | Level | What it contains |
|---|---|---|
| [`01-basic/hangman`](01-basic/hangman) | Basic (Fun Projects #7) | Terminal Hangman game with tests |
| [`02-intermediate/customer-segmentation`](02-intermediate/customer-segmentation) | Intermediate (#3 Clustering) | Customer segmentation with K-Means, Hierarchical and DBSCAN |
| [`03-advanced-project`](03-advanced-project) | Advanced (primary research project) | Calibrated, cost-sensitive early diabetes screening, with the thesis report |
| [`lab-exercises`](lab-exercises) | Lab work | Five notebooks: SVM, Clustering, PCA, Neural Networks, NLP |

## Headline result (advanced project)
On a held-out test set of 154 patients, a logistic-regression model with a **cost-based decision threshold (0.14)** detects **98.1%** of diabetic patients, compared with **48.1%** at the default threshold of 0.5. The price is lower specificity (51% instead of 82%), and the total cost under a 5:1 cost assumption falls from 158 to 54. Full details are in [`03-advanced-project/README.md`](03-advanced-project/README.md).

## How to run
```bash
pip install -r requirements.txt
jupyter notebook          # then open any .ipynb file
```
Run each notebook from its own folder, because data paths are relative (for example `../data/diabetes.csv`). On Google Colab, upload the repository folder and run the notebooks the same way.

## Repository structure
```
ml-capstone/
├── README.md
├── requirements.txt
├── 01-basic/hangman/            hangman.py, test_hangman.py, README.md, VIVA_NOTES.md
├── 02-intermediate/customer-segmentation/
│   ├── data/Mall_Customers.csv
│   ├── customer_segmentation.ipynb
│   ├── customer_segments.csv    (output: customers with their segment)
│   └── README.md, VIVA_NOTES.md
├── 03-advanced-project/
│   ├── data/diabetes.csv
│   ├── notebooks/diabetes_screening.ipynb
│   ├── figures/                 (9 figures used in the report)
│   ├── report/Thesis_Report.docx
│   └── README.md, VIVA_NOTES.md
└── lab-exercises/               lab01_svm ... lab05_nlp, README.md
```

## Data sources
- **Mall Customers** (200 customers): a public teaching dataset.
- **Pima Indians Diabetes** (768 patients): originally from the National Institute of Diabetes and Digestive and Kidney Diseases; first used for forecasting diabetes onset by Smith et al. (1988).
- Lab notebooks use datasets bundled with scikit-learn, or synthetic data generated in the notebook (stated clearly in each notebook).

## Reproducibility
All random seeds are fixed (`42`). Re-running a notebook from top to bottom reproduces the numbers shown in it and in the report.

## Honest notes
- The advanced project reports negative results as well as positive ones (for example, the engineered features did not help). See the thesis report.
- This is an academic exercise, not a validated medical tool.
