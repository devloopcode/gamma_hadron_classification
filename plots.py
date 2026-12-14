"""Plotting helpers for the MAGIC gamma telescope notebook."""

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

CLASS_STYLES = {
    1: {"label": "Gamma (signal)", "color": "#2a6fdb"},
    0: {"label": "Hadron (background)", "color": "#e8762b"},
}


def plot_feature_distributions(df, features, target_col, n_cols=5, bins=50):
    n_rows = int(np.ceil(len(features) / n_cols))
    fig, axes = plt.subplots(
        n_rows, n_cols,
        figsize=(3.6 * n_cols, 3.0 * n_rows),
        layout="constrained",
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

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncol=2,
               frameon=False, fontsize=10)
    fig.suptitle("Feature distributions by class", fontsize=14, fontweight="bold")
    return fig


def plot_correlation_heatmap(df, columns, method="pearson"):
    """Lower-triangle correlation heatmap with a diverging scale centered at 0."""
    corr = df[columns].corr(method=method)
    # Hide the upper triangle and diagonal (they repeat the lower triangle),
    # then drop the first row and last column, which would be fully masked
    mask = np.triu(np.ones_like(corr, dtype=bool))
    corr, mask = corr.iloc[1:, :-1], mask[1:, :-1]

    fig, ax = plt.subplots(figsize=(9, 7.5), layout="constrained")
    sns.heatmap(
        corr,
        mask=mask,
        cmap="RdBu_r",
        vmin=-1, vmax=1, center=0,
        annot=True, fmt=".2f", annot_kws={"size": 8},
        square=True,
        linewidths=0.5, linecolor="white",
        cbar_kws={"shrink": 0.75, "label": f"{method.capitalize()} correlation"},
        ax=ax,
    )
    ax.set_title("Feature correlation matrix", fontsize=14, fontweight="bold", pad=12)
    ax.tick_params(axis="x", rotation=45, labelsize=9)
    ax.tick_params(axis="y", rotation=0, labelsize=9)
    plt.setp(ax.get_xticklabels(), ha="right", rotation_mode="anchor")
    return fig
