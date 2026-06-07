"""
Branded chart generators for Information Experts.

Every function applies the brand matplotlib theme (palette series order, light
gridlines, no top/right spines, brand fonts) and writes a transparent-friendly
PNG you can drop straight into a deck, PDF, or doc. Keep charts clean: few
series, direct labels, orange for the series you want the eye to land on.

    from ie_charts import bar, grouped_bar, line, donut, hbar
    bar("rev.png", ["Q1","Q2","Q3","Q4"], [12,18,21,27], title="Revenue ($M)")

Requires: matplotlib, numpy  (pip install matplotlib numpy --break-system-packages)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ie_brand as ie
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SERIES = ie.CHART_SERIES
ORANGE, TEAL, SLATE, DEEPTEAL, LBG, CHARCOAL = SERIES

def _fig(w=7.2, h=4.0):
    ie.mpl_theme()
    fig, ax = plt.subplots(figsize=(w, h), dpi=200)
    return fig, ax

def _finish(fig, ax, path, title=None):
    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(path, transparent=True, bbox_inches="tight")
    plt.close(fig)
    return path

def bar(path, labels, values, title=None, highlight=None, ylabel=None):
    """Vertical bars. `highlight` (index) is drawn orange, the rest slate."""
    fig, ax = _fig()
    colors = [ORANGE if (highlight is None or i == highlight) else LBG
              for i in range(len(values))] if highlight is not None \
             else [ORANGE]*len(values)
    bars = ax.bar(labels, values, color=colors, width=0.62)
    for b, v in zip(bars, values):
        ax.text(b.get_x()+b.get_width()/2, v, f"{v}", ha="center", va="bottom",
                fontsize=10, color=CHARCOAL, fontweight="bold")
    if ylabel: ax.set_ylabel(ylabel)
    ax.margins(y=0.18)
    return _finish(fig, ax, path, title)

def grouped_bar(path, labels, series: dict, title=None, ylabel=None):
    """series: {name: [values]} — up to ~4 groups."""
    fig, ax = _fig()
    n = len(series); idx = np.arange(len(labels)); width = 0.8/n
    for i, (name, vals) in enumerate(series.items()):
        ax.bar(idx + i*width - 0.4 + width/2, vals, width, label=name,
               color=SERIES[i % len(SERIES)])
    ax.set_xticks(idx); ax.set_xticklabels(labels)
    if ylabel: ax.set_ylabel(ylabel)
    ax.legend(frameon=False, fontsize=10, ncol=n)
    ax.margins(y=0.18)
    return _finish(fig, ax, path, title)

def line(path, x, series: dict, title=None, ylabel=None):
    """series: {name: [values]} plotted as smooth-ish lines with markers."""
    fig, ax = _fig()
    for i, (name, vals) in enumerate(series.items()):
        ax.plot(x, vals, marker="o", linewidth=2.6, markersize=5,
                color=SERIES[i % len(SERIES)], label=name)
    if len(series) > 1:
        ax.legend(frameon=False, fontsize=10)
    if ylabel: ax.set_ylabel(ylabel)
    ax.margins(y=0.15)
    return _finish(fig, ax, path, title)

def donut(path, labels, values, title=None, center=None):
    """Donut chart in brand series colors with an optional center label."""
    fig, ax = _fig(5.2, 4.2)
    wedges, _ = ax.pie(values, colors=SERIES[:len(values)],
                       startangle=90, counterclock=False,
                       wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2))
    ax.set(aspect="equal")
    if center:
        ax.text(0, 0, center, ha="center", va="center", fontsize=22,
                fontweight="bold", color=ORANGE)
    ax.legend(wedges, [f"{l}  {v}%" for l, v in zip(labels, values)],
              frameon=False, fontsize=10, loc="center left",
              bbox_to_anchor=(1.0, 0.5))
    return _finish(fig, ax, path, title)

def hbar(path, labels, values, title=None, suffix="", highlight=0):
    """Horizontal bars, sorted as given; top item highlighted orange."""
    fig, ax = _fig(7.2, 0.55*len(labels)+1.2)
    y = np.arange(len(labels))[::-1]
    colors = [ORANGE if i == highlight else SLATE for i in range(len(labels))]
    ax.barh(y, values, color=colors, height=0.62)
    ax.set_yticks(y); ax.set_yticklabels(labels)
    for yi, v in zip(y, values):
        ax.text(v, yi, f" {v}{suffix}", va="center", ha="left",
                fontsize=10, color=CHARCOAL, fontweight="bold")
    ax.margins(x=0.16)
    ax.grid(visible=False, axis="y")
    return _finish(fig, ax, path, title)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    bar(f"{out}/chart-bar.png", ["Q1","Q2","Q3","Q4"], [12,18,21,27],
        title="Revenue ($M)", highlight=3)
    grouped_bar(f"{out}/chart-grouped.png", ["2023","2024","2025"],
                {"Inbound":[40,55,72], "Referral":[22,28,35]}, title="Leads by source")
    line(f"{out}/chart-line.png", ["Jan","Feb","Mar","Apr","May","Jun"],
         {"Organic":[1.0,1.4,1.9,2.3,3.0,3.8], "Paid":[0.8,1.0,1.1,1.4,1.6,1.9]},
         title="Site traffic (M)")
    donut(f"{out}/chart-donut.png", ["Web","Social","Automation","Other"],
          [42,28,21,9], title="Engagement mix", center="100%")
    hbar(f"{out}/chart-hbar.png",
         ["WordPress","Social","Automation","Brand","Video"],
         [38,27,18,11,6], title="Project mix (%)", suffix="%")
    print("Charts written to", out)
