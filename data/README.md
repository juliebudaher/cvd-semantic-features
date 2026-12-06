# Data

## Kaggle and Framingham

These two datasets are not redistributed here. Download them from Kaggle and place the CSV files in this folder:

| File | Source |
| --- | --- |
| `cardio_train.csv` | https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset |
| `framingham.csv` | https://www.kaggle.com/datasets/aasheesh200/framingham-heart-study-dataset |

## NHANES

The NHANES examination files (1999–2000 to 2009–2010) and the 2019 public-use linked mortality files are public data from the US National Center for Health Statistics. Download them and build the analysis cohort with:

```bash
python download_nhanes.py      # 72 files into data/nhanes/ (about 150 MB)
python nhanes_prepare.py       # writes data/nhanes_cohort.csv and data/nhanes_flow.csv
```

For convenience, the derived cohort (`nhanes_cohort.csv`, 13,294 participants before the plausibility limits; 13,194 analysed) and its record flow (`nhanes_flow.csv`) are included in this folder.
