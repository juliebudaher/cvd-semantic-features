"""Supplementary figures for round 3: calibration curves (Fig. S1) and decision curve (Fig. S2)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

R = "results_round3"
os.makedirs("figures", exist_ok=True)
COL = {"R1 Raw": "#0072B2", "R2 Semantic": "#E69F00", "R3 Raw+Semantic": "#009E73"}
LAB = {"R1 Raw": "R1 raw", "R2 Semantic": "R2 semantic only", "R3 Raw+Semantic": "R3 raw + semantic"}
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})

# Fig. S1 calibration curves
panels = [("cardio", "XGBoost", "Kaggle CVD (XGBoost)"), ("framingham", "LogReg", "Framingham (logistic regression)")]
panels = [p for p in panels if os.path.exists(f"{R}/{p[0]}_calibration_curves.csv")]
if panels:
    fig, axes = plt.subplots(1, len(panels), figsize=(3.4 * len(panels), 3.3))
    axes = [axes] if len(panels) == 1 else axes
    for ax, (ds, mod, title) in zip(axes, panels):
        c = pd.read_csv(f"{R}/{ds}_calibration_curves.csv")
        c = c[c.model == mod]
        hi = max(c.pred.max(), c.obs.max()) * 1.05
        ax.plot([0, hi], [0, hi], color="#999999", lw=1, ls="--", zorder=1)
        for rep, g in c.groupby("representation"):
            g = g.sort_values("decile")
            ax.plot(g.pred, g.obs, marker="o", ms=3.5, lw=1.6, color=COL[rep], label=LAB[rep], zorder=2)
        ax.set_xlim(0, hi); ax.set_ylim(0, hi)
        ax.set_xlabel("Mean predicted risk"); ax.set_ylabel("Observed event rate")
        ax.set_title(title, fontsize=9)
        ax.grid(color="#e6e6e6", lw=0.6)
    axes[0].legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig("figures/FigureS1_calibration.png", dpi=300)
    fig.savefig("figures/FigureS1_calibration.pdf")
    print("Fig S1 saved")

# Fig. S2 decision curve
p = f"{R}/framingham_decision_curve.csv"
if os.path.exists(p):
    d = pd.read_csv(p)
    fig, ax = plt.subplots(figsize=(4.6, 3.3))
    for rep in ["R1 Raw", "R2 Semantic", "R3 Raw+Semantic"]:
        g = d[(d.model == "LogReg") & (d.representation == rep)]
        ax.plot(g.threshold, g.net_benefit, lw=1.8, color=COL[rep], label=LAB[rep])
    g = d[d.model == "Treat all"]
    ax.plot(g.threshold, g.net_benefit, lw=1.2, color="#555555", ls=":", label="Treat all")
    ax.axhline(0, color="#999999", lw=1, ls="--", label="Treat none")
    ax.set_ylim(-0.02, 0.12); ax.set_xlim(0.05, 0.40)
    ax.set_xlabel("Threshold probability"); ax.set_ylabel("Net benefit")
    ax.grid(color="#e6e6e6", lw=0.6)
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig("figures/FigureS2_decision_curve.png", dpi=300)
    fig.savefig("figures/FigureS2_decision_curve.pdf")
    print("Fig S2 saved")
