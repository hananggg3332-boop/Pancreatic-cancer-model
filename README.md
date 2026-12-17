# PancreaPredict AI

**Try it online:** https://pancreapredict-hanan.streamlit.app ([العربية](https://pancreapredict-hanan.streamlit.app/?lang=ar))

Scores the risk of pancreatic cancer from proteins in a urine sample, with a dashboard that explains each score.

**This is a student research prototype. It is not a medical device and must not be used for diagnosis.**

![Checking a sample](screenshots/check.png)

## Results

Average of three rounds of 5-fold cross-validation on all 590 patients.

| Model | Cancer AUC | Cancers found with 10% false alarms | Three-group accuracy |
|---|---|---|---|
| **Gradient boosting** | 0.946 | 86.9% | 71.9% |
| Random forest | 0.942 | 85.3% | 72.1% |
| Logistic regression | 0.937 | 86.3% | 65.9% |
| SVM | 0.920 | 81.4% | 67.1% |
| KNN | 0.917 | 72.0% | 64.8% |
| Decision tree | 0.846 | 75.5% | 64.6% |

Gradient boosting is used in the dashboard. It has the best cancer score and works when a test was not done.

On a separate test of 118 patients it found 39 of 40 cancers with 8 false alarms among 78 others (AUC 0.98). A single test of this size can be lucky, so the table above is the number to trust.

**By stage**, it found 8 of 16 at stage I, 79 of 86 at stage II, 68 of 76 at stage III, 19 of 21 at stage IV. It misses half of the earliest cancers.

## What changed from the first version

The first version named one of three groups with a random forest and reached 75.4% accuracy on one test split. Repeated checks put that model at about 72%, and healthy and benign samples are hard to tell apart with these markers.

This version asks the more useful question first: cancer or not.

- Markers are on a log scale, and urine proteins are divided by creatinine to allow for diluted samples.
- Missing CA19-9 and REG1A values stay missing. They are no longer filled with the median.
- The alarm level is set on the training patients so that about 9 in 10 people without cancer stay below it.

## Checks

- All healthy samples came from one centre. Inside that centre alone the AUC is 0.95, so the model is not just telling centres apart.
- For patients without a CA19-9 blood test the AUC is 0.92, against 0.95 for the rest.

## Data

[Debernardi et al. (2020), PLOS Medicine](https://doi.org/10.1371/journal.pmed.1003489): 183 healthy people, 208 with benign disease and 199 with pancreatic cancer. Inputs are age, sex, CA19-9, creatinine, LYVE1, REG1B, TFF1 and REG1A.

## Run it

```
pip install -r requirements.txt
streamlit run app.py
```

To train again, run `python train.py`. It takes about a minute.

## Files

- `app.py`, `common.py`, `views/`: the dashboard
- `features.py`: inputs and feature preparation
- `train.py`: compares the models, sets the alarm level and saves the results
- `models.joblib`, `metrics.json`, `test_patients.csv`: made by `train.py`
- `01_Data_Understanding_EDA.ipynb`: data exploration
- `pancreatic_cancer_model.ipynb`: the first comparison of five models

## Limits

- One study, with no outside hospital to confirm the results.
- Cancer is far more common in this data than in real screening, where most alarms would be false.

## Team

Data Mining project, Delta University.
[hananggg3332-boop](https://github.com/hananggg3332-boop) (Hanan Dahi), [buthaina-dev](https://github.com/buthaina-dev), [mariamehap](https://github.com/mariamehap), [unmoody2027-svg](https://github.com/unmoody2027-svg), [a74801221-prog](https://github.com/a74801221-prog)
