"""Same-abstract clustering used by the analysis module.

Linkage: https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html
Tree cuts: https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.cut_tree.html
"""

import matplotlib
from matplotlib import pyplot as plt
from matplotlib.patches import Patch, Rectangle
import numpy as np
from scipy.cluster.hierarchy import cut_tree, dendrogram, linkage
from scipy.spatial.distance import squareform

from .analysis_config import RESULT_DIRS
from .plot_overview import japanese_font
from .text_processing import normalized_bigrams


CLUSTERS = {"math.OC": 15, "cs.DS": 12}


def plot_cooccurrence(category, papers, aliases, ranked, window):
    # Reuse the selected corpus and ranking, avoiding a second snapshot read.
    terms = [row["語句"] for row in ranked]
    index = {term: i for i, term in enumerate(terms)}
    documents = [paper for paper in papers
                 if paper.submitted.strftime("%Y-%m") in window and paper.abstract.strip()]
    presence = np.zeros((len(documents), len(terms)), dtype=np.int64)
    for row, paper in enumerate(documents):
        for term in normalized_bigrams(paper.abstract, aliases) & index.keys():
            presence[row, index[term]] = 1
    counts = presence.sum(axis=0)
    assert counts.tolist() == [row["直近12か月件数"] for row in ranked]
    assert np.all((counts > 0) & (counts < len(documents)))
    cooccurrence = presence.T @ presence
    # Explicit phi calculation checks the binary-correlation interpretation.
    numerator = len(documents) * cooccurrence - np.outer(counts, counts)
    scale = np.sqrt(counts * (len(documents) - counts))
    # This symmetric expression avoids tiny asymmetric rounding in corrcoef.
    correlation = numerator / np.outer(scale, scale)
    assert np.allclose(correlation, np.corrcoef(presence, rowvar=False))
    plot_clusters(category, terms, correlation, window)


def plot_clusters(category, terms, correlation, window):
    distance = np.clip(1 - correlation, 0, 2)
    np.fill_diagonal(distance, 0)
    tree = linkage(squareform(distance), method="average", optimal_ordering=True)
    number = CLUSTERS[category]
    assert 1 <= number <= len(terms)
    raw = cut_tree(tree, n_clusters=number).ravel()
    order = dendrogram(tree, no_plot=True)["leaves"]
    numbering = {old: new for new, old in enumerate(dict.fromkeys(raw[order]))}
    groups = np.array([numbering[group] for group in raw])
    colors = [matplotlib.colors.to_hex(color) for color in plt.get_cmap("tab20").colors[::2]][:number]
    node_groups = dict(enumerate(groups))
    for row, merge in enumerate(tree):
        left, right = (node_groups[int(child)] for child in merge[:2])
        node_groups[len(terms) + row] = left if left == right else -1
    for group in range(number):
        members = np.flatnonzero(groups == group)
        values = correlation[np.ix_(members, members)]
        mean = (values.sum() - np.trace(values)) / (len(members) * (len(members) - 1)) if len(members) > 1 else 0
        print(f"{category} C{group + 1} ({len(members)}, mean phi={mean:.3f}): "
              + ", ".join(terms[i] for i in members), flush=True)
    with matplotlib.rc_context({"font.family": [japanese_font()], "axes.unicode_minus": False}):
        figure = plt.figure(figsize=(24, 26))
        try:
            grid = figure.add_gridspec(2, 2, height_ratios=(2, 20), width_ratios=(20, 0.45),
                                      left=0.16, right=0.93, bottom=0.19, top=0.90,
                                      hspace=0.02, wspace=0.03)
            tree_axis = figure.add_subplot(grid[0, 0])
            dendrogram(tree, ax=tree_axis, no_labels=True,
                       link_color_func=lambda node: colors[node_groups[node] % len(colors)]
                       if node_groups[node] >= 0 else "#777777")
            tree_axis.set_ylabel("距離 (1 − 相関)", fontsize=11)
            tree_axis.spines[["top", "right", "bottom"]].set_visible(False)
            tree_axis.tick_params(axis="x", bottom=False)
            axis = figure.add_subplot(grid[1, 0])
            values = correlation[np.ix_(order, order)].copy()
            np.fill_diagonal(values, np.nan)
            image = axis.imshow(np.ma.masked_invalid(values), cmap="RdBu_r", vmin=-1, vmax=1,
                                interpolation="nearest", aspect="auto")
            labels = [terms[i] for i in order]
            axis.set_xticks(range(len(terms)), labels, rotation=90, fontsize=10)
            axis.set_yticks(range(len(terms)), labels, fontsize=10)
            ordered = groups[order]
            for ticks in (axis.get_xticklabels(), axis.get_yticklabels()):
                for tick, group in zip(ticks, ordered, strict=True):
                    tick.set_color(colors[group % len(colors)])
            for group in range(number):
                positions = np.flatnonzero(ordered == group)
                assert positions[-1] - positions[0] + 1 == len(positions)
                start = positions[0] - 0.5
                axis.add_patch(Rectangle((start, start), len(positions), len(positions), fill=False,
                                         edgecolor=colors[group % len(colors)], linewidth=2))
            bar = figure.colorbar(image, cax=figure.add_subplot(grid[1, 1]))
            bar.set_label("同じabstract内での出現の相関 (φ係数)", fontsize=12)
            figure.suptitle(f"{category}: TOP100語句の共起クラスター\n"
                           f"対象期間 {window[0]}〜{window[-1]} / 平均連結法・{number}クラスター",
                           fontsize=24, y=0.98)
            figure.legend(handles=[Patch(color=colors[group % len(colors)],
                                         label=f"C{group + 1}: {np.sum(groups == group)}語句")
                                   for group in range(number)],
                          loc="upper center", bbox_to_anchor=(0.55, 0.938),
                          ncol=min(number, 6), fontsize=12)
            output = RESULT_DIRS[category] / "overview"
            output.mkdir(parents=True, exist_ok=True)
            path = output / "cooccurrence.png"
            figure.savefig(path, dpi=160)
            print(f"Figure: {path}", flush=True)
        finally:
            plt.close(figure)
