"""Analisis SHAP untuk model regresi logistik stunting (LinearExplainer)."""
import numpy as np
import shap
from logistic_reg import fit_model, FEATURES


def compute_shap():
    res = fit_model()
    X = res["scaler"].transform(res["df"][FEATURES].to_numpy(dtype=float))
    explainer = shap.LinearExplainer(res["model"], X)
    values = explainer.shap_values(X)
    importance = np.abs(values).mean(axis=0)
    table = sorted(zip(FEATURES, importance), key=lambda t: -t[1])
    return {"shap_values": values, "importance": table, "base_value": float(np.ravel(explainer.expected_value)[0]),
            "X_scaled": X, "df": res["df"], "coefs": res["coefs"]}


if __name__ == "__main__":
    r = compute_shap()
    print("base value (log-odds):", round(r["base_value"], 3))
    for name, imp in r["importance"]:
        print(f"  {name}: mean |SHAP| = {imp:.3f}")
