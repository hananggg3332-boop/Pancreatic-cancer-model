# PancreaPredict AI

Compares five classifiers that separate healthy people, benign disease and pancreatic cancer using urine biomarkers, with a Streamlit dashboard to explore the results.

**This is a student research prototype. It is not a medical device and must not be used for diagnosis.**

![Dashboard home page](screenshots/home.png)

## Results

Test set of 118 patients, 20% of the data, kept apart from training.

| Model | Accuracy | Macro F1 | Cancer recall |
|---|---|---|---|
| **Random Forest** | **75.4%** | **0.750** | **92.5%** |
| Logistic Regression | 67.8% | 0.664 | 85.0% |
| SVM | 67.8% | 0.661 | 82.5% |
| KNN | 63.6% | 0.632 | 75.0% |
| Decision Tree | 60.2% | 0.597 | 77.5% |

The Random Forest found 37 of the 40 cancer cases. It is weaker at telling healthy people from benign disease: 18 of those 78 people were mixed up between the two groups, and 8 more were flagged as cancer.

## Data

[Debernardi et al. (2020), PLOS Medicine](https://doi.org/10.1371/journal.pmed.1003489): 590 patients, 183 healthy, 208 benign and 199 cancer. The models use age, sex, plasma CA19-9, creatinine, LYVE1, REG1B, TFF1 and REG1A. CA19-9 is missing for 240 patients and REG1A for 284, and both are filled with the median.

## Run it

```
pip install -r requirements.txt
streamlit run app.py
```

| Page | What it shows |
|---|---|
| Home | Patient groups and ages |
| Data analysis | Biomarker distributions and correlations |
| Model performance | Scores and confusion matrix for each model |
| Prediction | Try biomarker values |
| Explainability | Which inputs matter most to the Random Forest |

## Files

- `01_Data_Understanding_EDA.ipynb`: data exploration and preprocessing
- `pancreatic_cancer_model.ipynb`: training and comparison
- `best_model.joblib`: the trained Random Forest
- `app.py`, `pages/`, `style.py`: the dashboard

## Limits

- One dataset and a small test set, so the scores could shift on new patients.
- No external validation.

## Team

University project, Delta University.
[hananggg3332-boop](https://github.com/hananggg3332-boop) (Hanan Dahi), [buthaina-dev](https://github.com/buthaina-dev), [mariamehap](https://github.com/mariamehap), [unmoody2027-svg](https://github.com/unmoody2027-svg), [a74801221-prog](https://github.com/a74801221-prog)
