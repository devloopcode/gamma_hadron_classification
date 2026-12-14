"""Plotting helpers for the MAGIC gamma telescope notebook."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

CLASS_STYLES = {
    1: {"label": "Gamma (signal)", "color": "#2a6fdb"},
    0: {"label": "Hadron (background)", "color": "#e8762b"},
}


def plot_feature_distributions(df, features, target_col, n_cols=5, bins=50):
    n_rows = int(np.ceil(len(features) / n_cols))
    fig, axes = plt.subplots(
        n_rows, n_cols,
        figsize=(3.6 * n_cols, 3.0 * n_rows + 0.9),
    )
    axes = np.atleast_1d(axes).ravel()

    for ax, feature in zip(axes, features):
        edges = np.histogram_bin_edges(df[feature], bins=bins)

        for cls, style in CLASS_STYLES.items():
            values = df.loc[df[target_col] == cls, feature]
            ax.hist(values, bins=edges, density=True, histtype="stepfilled",
                    color=style["color"], alpha=0.25)
            ax.hist(values, bins=edges, density=True, histtype="step",
                    color=style["color"], linewidth=1.4, label=style["label"])

        ax.set_title(feature, fontsize=11, fontweight="semibold")
        ax.tick_params(labelsize=8)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)

    for ax in axes[::n_cols]:
        ax.set_ylabel("Density", fontsize=9)


    for ax in axes[len(features):]:
        ax.set_visible(False)

    # Color key at the top, under the title, with filled swatches
    handles = [
        Patch(facecolor=style["color"], edgecolor=style["color"], alpha=0.6,
              label=style["label"])
        for style in CLASS_STYLES.values()
    ]
    fig.suptitle("Feature distributions by class", fontsize=14,
                 fontweight="bold", y=0.995)
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.955),
               ncol=len(handles), frameon=False, fontsize=11,
               handlelength=1.6, columnspacing=2.5)
    fig.tight_layout(rect=(0, 0, 1, 0.925))
    return fig
