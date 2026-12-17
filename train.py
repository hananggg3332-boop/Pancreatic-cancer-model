"""Train and measure both models, then save them for the dashboard.

Run:  python train.py      (about three minutes)

Screening model: cancer, or not cancer.
Group model:     healthy, benign disease, or cancer.
"""
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, roc_auc_score, roc_curve
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

from features import DATA_FILE, INPUTS, make_features

SEED = 42
REPEATS = 3
WANTED_SPECIFICITY = 0.90


def boosting():
    return HistGradientBoostingClassifier(learning_rate=0.04, max_iter=110, max_leaf_nodes=6, min_samples_leaf=15,
                                          l2_regularization=3, random_state=SEED)


def candidates():
    fill, scale = lambda: SimpleImputer(strategy="median"), StandardScaler
    return {
        "Gradient boosting": boosting(),
        "Random forest": make_pipeline(fill(), RandomForestClassifier(300, min_samples_leaf=3, class_weight="balanced", random_state=SEED, n_jobs=-1)),
        "Logistic regression": make_pipeline(fill(), scale(), LogisticRegression(C=0.3, max_iter=3000, class_weight="balanced")),
        "SVM": make_pipeline(fill(), scale(), SVC(C=1.5, probability=True, class_weight="balanced", random_state=SEED)),
        "KNN": make_pipeline(fill(), scale(), KNeighborsClassifier(15)),
        "Decision tree": make_pipeline(fill(), DecisionTreeClassifier(max_depth=5, class_weight="balanced", random_state=SEED)),
    }


def folds(seed):
    return StratifiedKFold(5, shuffle=True, random_state=seed)


def sensitivity_at(y, p, specificity):
    fpr, tpr, _ = roc_curve(y, p)
    return float(tpr[fpr <= 1 - specificity + 1e-9].max())


def main():
    df = pd.read_csv(DATA_FILE)
    X, group = make_features(df), df["diagnosis"]
    cancer = (group == 3).astype(int)

    # 1. Compare on repeated cross-validation over all patients
    rows, pooled = [], []
    for name, model in candidates().items():
        auc, sens, acc, f1 = [], [], [], []
        for seed in range(REPEATS):
            p = cross_val_predict(model, X, cancer, cv=folds(seed), method="predict_proba")[:, 1]
            g = cross_val_predict(model, X, group, cv=folds(seed))
            auc.append(roc_auc_score(cancer, p))
            sens.append(sensitivity_at(cancer, p, WANTED_SPECIFICITY))
            acc.append(accuracy_score(group, g))
            f1.append(f1_score(group, g, average="macro"))
            if name == "Gradient boosting":
                pooled.append(p)
        rows.append({"Model": name, "Cancer AUC": np.mean(auc), "Cancer found at 90% specificity": np.mean(sens),
                     "Three-group accuracy": np.mean(acc), "Three-group F1": np.mean(f1)})
        print({k: v if isinstance(v, str) else round(float(v), 3) for k, v in rows[-1].items()}, flush=True)

    # Is the score only a difference between hospitals? Check inside the largest one.
    p = np.mean(pooled, axis=0)
    one_site = df["sample_origin"] == "BPTB"
    site_auc = roc_auc_score(cancer[one_site], p[one_site])
    with_ca, without = df["plasma_CA19_9"].notna(), df["plasma_CA19_9"].isna()

    # 2. Held-out test. The alarm level comes from the training part only.
    X_tr, X_te, g_tr, g_te = train_test_split(X, group, test_size=0.2, stratify=group, random_state=SEED)
    c_tr, c_te = (g_tr == 3).astype(int), (g_te == 3).astype(int)
    inner = np.mean([cross_val_predict(boosting(), X_tr, c_tr, cv=folds(s), method="predict_proba")[:, 1] for s in range(REPEATS)], axis=0)
    level = float(np.quantile(inner[c_tr == 0], WANTED_SPECIFICITY))
    screen, grouper = boosting().fit(X_tr, c_tr), boosting().fit(X_tr, g_tr)
    p_te, g_hat = screen.predict_proba(X_te)[:, 1], grouper.predict(X_te)
    fpr, tpr, _ = roc_curve(c_te, p_te)

    # 3. How early? Every cancer patient scored by models that never saw them.
    level_all = float(np.quantile(p[cancer == 0], WANTED_SPECIFICITY))
    early = df["stage"].astype(str).str.upper().str.replace("STAGE", "").str.strip().str.extract(r"^(IV|III|II|I)")[0]
    stages = {s: [int((p[(cancer == 1) & (early == s)] >= level_all).sum()), int(((cancer == 1) & (early == s)).sum())] for s in ("I", "II", "III", "IV")}

    metrics = {
        "models": rows,
        "alarm_level": level,
        "test": {"n": len(X_te), "auc": roc_auc_score(c_te, p_te), "sensitivity": float((p_te[c_te == 1] >= level).mean()),
                 "specificity": float((p_te[c_te == 0] < level).mean()),
                 "cancer_matrix": confusion_matrix(c_te, p_te >= level).tolist(),
                 "group_accuracy": accuracy_score(g_te, g_hat), "group_f1": f1_score(g_te, g_hat, average="macro"),
                 "group_matrix": confusion_matrix(g_te, g_hat).tolist(), "roc": [fpr.tolist(), tpr.tolist()]},
        "stages": stages,
        "checks": {"one_site_auc": site_auc, "auc_with_ca19_9": roc_auc_score(cancer[with_ca], p[with_ca]),
                   "auc_without_ca19_9": roc_auc_score(cancer[without], p[without])},
    }
    joblib.dump({"screen": screen, "group": grouper, "alarm_level": level}, "models.joblib", compress=3)
    json.dump(metrics, open("metrics.json", "w"), indent=1)
    df.loc[X_te.index, ["sample_id", *INPUTS, "diagnosis", "stage"]].to_csv("test_patients.csv", index=False)
    print(json.dumps({k: metrics[k] for k in ("alarm_level", "stages", "checks")}), {k: v for k, v in metrics["test"].items() if k != "roc"})


if __name__ == "__main__":
    main()
