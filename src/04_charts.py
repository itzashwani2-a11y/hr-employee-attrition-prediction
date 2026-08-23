"""04_charts.py - figures. Same visual system used across the portfolio."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "outputs" / "tables"
FIG = ROOT / "outputs" / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BLUE = "#2a78d6"; ORANGE = "#eb6834"; RED = "#e34948"
INK = "#0b0b0b"; INK_2 = "#52514e"; GRID = "#e5e4e0"; SURFACE = "#fcfcfb"

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "axes.edgecolor": GRID,
    "axes.labelcolor": INK_2, "axes.titlecolor": INK, "text.color": INK,
    "xtick.color": INK_2, "ytick.color": INK_2, "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "grid.color": GRID, "grid.linewidth": 0.8,
})


def style(ax, ylabel=""):
    ax.grid(axis="y", alpha=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.set_ylabel(ylabel, fontsize=9)
    ax.tick_params(length=0)


def fig_department():
    d = pd.read_csv(TAB / "q2_department.csv").sort_values("attrition_rate_pct", ascending=False)
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    colors = [RED] + [BLUE] * (len(d) - 1)
    bars = ax.bar(d["department"], d["attrition_rate_pct"], color=colors, width=0.6, zorder=3)
    for b, v in zip(bars, d["attrition_rate_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.02, f"{v:.1f}%", ha="center", va="bottom", fontsize=9, color=INK_2)
    style(ax, "attrition rate (%)")
    ax.set_ylim(0, d["attrition_rate_pct"].max() * 1.2)
    ax.set_title("Attrition rate by department", fontsize=12, loc="left", pad=12)
    ax.tick_params(axis="x", labelsize=8.5, rotation=15)
    fig.tight_layout()
    fig.savefig(FIG / "01_attrition_by_department.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_stalled():
    d = pd.read_csv(TAB / "q4_stalled_promotion.csv")
    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    colors = [RED, BLUE]
    bars = ax.bar(d["promotion_status"], d["attrition_rate_pct"], color=colors, width=0.5, zorder=3)
    for b, v in zip(bars, d["attrition_rate_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.02, f"{v:.1f}%", ha="center", va="bottom", fontsize=10, color=INK_2)
    style(ax, "attrition rate (%)")
    ax.set_ylim(0, d["attrition_rate_pct"].max() * 1.2)
    ax.set_title("Stalled promotions are a major attrition trigger", fontsize=12, loc="left", pad=12)
    ax.tick_params(axis="x", labelsize=9)
    fig.tight_layout()
    fig.savefig(FIG / "02_stalled_promotion.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_satisfaction():
    d = pd.read_csv(TAB / "q3_satisfaction.csv")
    order = ["Low (1-2)", "Medium (3)", "High (4-5)"]
    d = d.set_index("satisfaction_band").loc[order].reset_index()
    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    colors = [RED, ORANGE, BLUE]
    bars = ax.bar(d["satisfaction_band"], d["attrition_rate_pct"], color=colors, width=0.5, zorder=3)
    for b, v in zip(bars, d["attrition_rate_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.02, f"{v:.1f}%", ha="center", va="bottom", fontsize=10, color=INK_2)
    style(ax, "attrition rate (%)")
    ax.set_ylim(0, d["attrition_rate_pct"].max() * 1.2)
    ax.set_title("Satisfaction score is a strong attrition signal", fontsize=12, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(FIG / "03_satisfaction_band.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_department()
    fig_stalled()
    fig_satisfaction()
    print("figures written to outputs/figures/")
