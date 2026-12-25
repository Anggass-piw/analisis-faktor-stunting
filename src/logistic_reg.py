"""Regresi logistik determinan stunting tingkat kabupaten/kota."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["poverty_rate", "sanitation_pct", "education_years", "healthcare_access", "low_birthweight_pct", "clean_water_pct"]


def load_data(path=ROOT / "data/stunting_indicators.csv"):
    df = pd.read_csv(path)
    df["stunting_high"] = (df["stunting_pct"] > 21.5).astype(int)
    return df


def fit_model(df=None, seed=42):
    if df is None:
        df = load_data()
    X = df[FEATURES].to_numpy(dtype=float); y = df["stunting_high"].to_numpy()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=seed, stratify=y)
    scaler = StandardScaler().fit(Xtr)
    model = LogisticRegression(max_iter=1000, C=1.0).fit(scaler.transform(Xtr), ytr)
    prob = model.predict_proba(scaler.transform(Xte))[:, 1]
    pred = (prob >= 0.5).astype(int)
    coefs = pd.DataFrame({"feature": FEATURES, "coef": model.coef_[0],
                          "odds_ratio": np.exp(model.coef_[0])}).sort_values("coef", key=np.abs, ascending=False)
    return {"model": model, "scaler": scaler, "df": df, "coefs": coefs,
            "metrics": {"accuracy": round(float(accuracy_score(yte, pred)), 3),
                        "roc_auc": round(float(roc_auc_score(yte, prob)), 3)},
            "report": classification_report(yte, pred, target_names=["stunting rendah", "stunting tinggi"], output_dict=True)}


if __name__ == "__main__":
    res = fit_model()
    print("metrik:", res["metrics"])
    print(res["coefs"].round(3).to_string(index=False))
