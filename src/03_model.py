"""03_model.py - logistic regression: what drives attrition?"""
import json
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "tables"
CATEGORICAL = ["department"]
NUMERIC = ["tenure_years", "monthly_salary", "satisfaction_score",
           "num_promotions_5y", "distance_from_home_km"]
BOOL = ["overtime_flag"]


def main():
    df = pd.read_csv(ROOT / "data" / "raw" / "employees.csv")
    df["overtime_flag"] = df["overtime_flag"].astype(int)
    df["y"] = df["attrited"].astype(int)

    X = df[CATEGORICAL + NUMERIC + BOOL]
    y = df["y"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

    pre = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
        ("num", StandardScaler(), NUMERIC + BOOL),
    ])
    clf = Pipeline([("prep", pre), ("model", LogisticRegression(max_iter=1000))])
    clf.fit(X_tr, y_tr)
    pred = clf.predict(X_te)
    proba = clf.predict_proba(X_te)[:, 1]

    metrics = {
        "accuracy": round(accuracy_score(y_te, pred), 4),
        "f1_score": round(f1_score(y_te, pred), 4),
        "roc_auc": round(roc_auc_score(y_te, proba), 4),
        "baseline_attrition_rate": round(y.mean(), 4),
    }
    print(metrics)

    ohe_names = clf.named_steps["prep"].named_transformers_["cat"].get_feature_names_out(CATEGORICAL)
    all_names = list(ohe_names) + NUMERIC + BOOL
    coefs = clf.named_steps["model"].coef_[0]
    imp = (pd.DataFrame({"feature": all_names, "coefficient": coefs})
           .assign(abs_coef=lambda d: d["coefficient"].abs())
           .sort_values("abs_coef", ascending=False).head(10).drop(columns="abs_coef"))
    imp["coefficient"] = imp["coefficient"].round(3)
    imp.to_csv(OUT / "model_top_drivers.csv", index=False)
    print(imp.to_string(index=False))
    (OUT / "model_metrics.json").write_text(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
