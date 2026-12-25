"""Grafik laporan: odds ratio, kontribusi SHAP, dan sebaran stunting."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from shap_analysis import compute_shap

ROOT = Path(__file__).resolve().parents[1]


def make_charts(out=ROOT / "stunting_charts.png"):
    r = compute_shap()
    coefs = r["coefs"].sort_values("coef")
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    axes[0].barh(coefs["feature"], coefs["odds_ratio"], color=["#c62828" if c > 0 else "#1565c0" for c in coefs["coef"]])
    axes[0].axvline(1.0, color="black", ls="--", lw=1)
    axes[0].set_title("Odds Ratio (per 1 SD)"); axes[0].set_xlabel("Odds ratio"); axes[0].grid(alpha=0.3, axis="x")
    names = [n for n, _ in r["importance"]]; vals = [v for _, v in r["importance"]]
    axes[1].barh(names[::-1], vals[::-1], color="#2e7d32")
    axes[1].set_title("Kepentingan fitur (mean |SHAP|)"); axes[1].set_xlabel("mean |SHAP| (log-odds)"); axes[1].grid(alpha=0.3, axis="x")
    df = r["df"]
    axes[2].scatter(df["poverty_rate"], df["stunting_pct"], c=df["stunting_high"], cmap="RdYlGn_r", s=28, edgecolor="black", linewidth=0.3)
    axes[2].axhline(21.5, color="red", ls="--", lw=1, label="ambang 21,5%")
    axes[2].set_xlabel("Kemiskinan (%)"); axes[2].set_ylabel("Prevalensi stunting (%)"); axes[2].set_title("Kemiskinan vs Stunting"); axes[2].legend(); axes[2].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, r


if __name__ == "__main__":
    out, r = make_charts()
    print("peta faktor teratas:", [n for n, _ in r["importance"][:3]])
    print("gambar:", out)
