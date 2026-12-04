"""Shared chart style and helpers for main.ipynb."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import FuncFormatter

FIG_DIR = Path(__file__).resolve().parent.parent / 'reports' / 'figures'

# Green palette: one hue stepped light -> dark (monotone lightness, light end >= 2:1 on white)
GREEN_LIGHT, GREEN, GREEN_DARK = '#7dc283', '#3a9a46', '#15562a'
GREY = '#b5b5b5'
SEQ = LinearSegmentedColormap.from_list('seq_green', ['#f1f8f1', '#b5dcb7', '#5fb367', '#26773a', '#0b3a17'])
# Diverging for indices: brown = under-represented, grey = average, green = over-represented
DIV = LinearSegmentedColormap.from_list('div_green', ['#8c5a2b', '#d9bd98', '#efefef', '#8fcf95', '#15562a'])
TIER_COLORS = {'Budget': GREEN_LIGHT, 'Mainstream': GREEN, 'Premium': GREEN_DARK}


def apply_style():
    """Set the shared matplotlib style and make sure the figure folder exists."""
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    mpl.rcParams.update({
        'figure.dpi': 110, 'savefig.dpi': 150, 'savefig.bbox': 'tight',
        'font.size': 10, 'axes.titlesize': 12, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
        'axes.spines.top': False, 'axes.spines.right': False,
        'axes.edgecolor': '#999999', 'axes.labelcolor': '#444444',
        'xtick.color': '#666666', 'ytick.color': '#666666', 'text.color': '#191919',
        'axes.grid': True, 'grid.color': '#e9e9e9', 'grid.linewidth': 0.8, 'axes.axisbelow': True,
        'legend.frameon': False,
    })


def save(fig, name):
    """Save a figure to reports/figures/<name>.png."""
    fig.savefig(FIG_DIR / f'{name}.png')


def commas(ax, axis='y', prefix=''):
    """Thousand separators (and optional prefix such as $) on an axis."""
    fmt = FuncFormatter(lambda v, _: f'{prefix}{v:,.0f}')
    (ax.yaxis if axis == 'y' else ax.xaxis).set_major_formatter(fmt)


def annotate_heatmap(ax, values, fmt, threshold):
    """Write each cell's value on a heatmap; white text above the threshold."""
    for i in range(values.shape[0]):
        for j in range(values.shape[1]):
            v = values[i, j]
            ax.text(j, i, format(v, fmt), ha='center', va='center', fontsize=9,
                    color='white' if v > threshold else '#191919')


def plot_index(tbl, title, name, labels=None, figsize=(11, 5)):
    """Diverging heatmap of an index table (100 = average), saved as <name>.png."""
    fig, ax = plt.subplots(figsize=figsize)
    lim = max(abs(tbl.values - 100).max(), 1)
    ax.imshow(tbl.values, cmap=DIV, vmin=100 - lim, vmax=100 + lim, aspect='auto')
    for i in range(tbl.shape[0]):
        for j in range(tbl.shape[1]):
            v = tbl.values[i, j]
            ax.text(j, i, f'{v:.0f}', ha='center', va='center', fontsize=8.5,
                    color='white' if abs(v - 100) > lim * 0.6 else '#191919')
    ax.set_xticks(range(tbl.shape[1]), labels or tbl.columns, rotation=25, ha='right')
    ax.set_yticks(range(tbl.shape[0]), tbl.index)
    ax.grid(False)
    ax.set_title(title)
    save(fig, name)
    plt.show()
