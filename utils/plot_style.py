"""
plot_style.py — Consistent visualization styling for all tutorial notebooks.

Usage:
    from utils import set_retail_style, format_eur, PALETTE_CAT
    set_retail_style()
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ---------------------------------------------------------------------------
# Color palettes
# ---------------------------------------------------------------------------
PALETTE_CAT = [
    "#2E86AB",  # blue
    "#A23B72",  # magenta
    "#F18F01",  # orange
    "#C73E1D",  # red
    "#3B1F2B",  # dark
    "#44BBA4",  # teal
    "#E94F37",  # coral
    "#393E41",  # charcoal
    "#8ACB88",  # green
    "#FFBA49",  # gold
]

PALETTE_SEQ = "YlOrRd"  # sequential colormap for heatmaps


def set_retail_style():
    """Apply consistent matplotlib/seaborn style across all notebooks."""
    sns.set_theme(style="whitegrid", font_scale=1.1)
    plt.rcParams.update({
        "figure.figsize": (12, 6),
        "figure.dpi": 100,
        "axes.prop_cycle": plt.cycler(color=PALETTE_CAT),
        "axes.titlesize": 14,
        "axes.titleweight": "bold",
        "axes.labelsize": 12,
        "legend.fontsize": 10,
        "legend.frameon": True,
        "legend.fancybox": True,
        "grid.alpha": 0.3,
    })


# ---------------------------------------------------------------------------
# Formatters
# ---------------------------------------------------------------------------
def format_eur(value: float, decimals: int = 2) -> str:
    """Format a number as Euro currency string."""
    return f"EUR {value:,.{decimals}f}"


def eur_axis_formatter(decimals: int = 0):
    """Return a matplotlib FuncFormatter for Euro amounts on axes."""
    return mticker.FuncFormatter(lambda x, _: f"EUR {x:,.{decimals}f}")


def pct_axis_formatter(decimals: int = 1):
    """Return a matplotlib FuncFormatter for percentages on axes."""
    return mticker.FuncFormatter(lambda x, _: f"{x:.{decimals}f}%")


# ---------------------------------------------------------------------------
# Plot helpers
# ---------------------------------------------------------------------------
def add_pareto_line(ax, values, color="#C73E1D", linewidth=2):
    """Overlay a cumulative Pareto curve on an existing bar chart axis."""
    import numpy as np
    sorted_vals = np.sort(values)[::-1]
    cumulative = np.cumsum(sorted_vals) / sorted_vals.sum() * 100
    ax2 = ax.twinx()
    ax2.plot(range(len(cumulative)), cumulative, color=color, linewidth=linewidth,
             marker="o", markersize=3, label="Cumulative %")
    ax2.axhline(80, color=color, linestyle="--", alpha=0.5)
    ax2.set_ylabel("Cumulative %")
    ax2.set_ylim(0, 105)
    return ax2


def annotate_bars(ax, fmt="{:.0f}", fontsize=9):
    """Add value labels on top of bar chart bars."""
    for bar in ax.patches:
        height = bar.get_height()
        if height > 0:
            ax.text(
                bar.get_x() + bar.get_width() / 2, height,
                fmt.format(height),
                ha="center", va="bottom", fontsize=fontsize,
            )
