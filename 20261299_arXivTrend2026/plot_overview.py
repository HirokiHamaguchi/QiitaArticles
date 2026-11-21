"""Monthly volume and TOP100 counts with overlaid year-on-year differences.

Public API: https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html
Layout: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html
"""

import math

from analysis_config import CONTROL_CATEGORIES


FONT_FAMILIES = ("Yu Gothic", "Meiryo", "Noto Sans CJK JP", "IPAexGothic", "MS Gothic")
BASE = "#91b8cf"
INCREASE = "#20877f"
DECREASE = "#b75e58"


def japanese_font():
    from matplotlib import font_manager

    available = set(font_manager.get_font_names())
    for family in FONT_FAMILIES:
        if family in available:
            return family
    raise RuntimeError("日本語フォントが見つかりません。FONT_FAMILIESに既存フォントを指定してください")


def plot_selected(rows, totals, windows, output, category):
    import matplotlib
    from matplotlib import pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    family = japanese_font()
    groups = [rows[start:start + 25] for start in range(0, len(rows), 25)]
    # Proportional axes heights preserve the same physical height per paper.
    # Reserve a fixed count margin for the enlarged two-line annotations.
    limits = [50 * math.ceil((max(max(r["直近12か月件数"], r["直前12か月件数"])
                                 for r in group) + 50) / 50) for group in groups]
    with matplotlib.rc_context({"font.family": [family], "axes.unicode_minus": False}):
        figure, axes = plt.subplots(len(groups), 1, figsize=(28, 24), height_ratios=limits,
                                    squeeze=False, layout="constrained")
        try:
            for panel, axis in enumerate(axes[:, 0]):
                group = groups[panel]
                x = list(range(len(group)))
                current = [r["直近12か月件数"] for r in group]
                previous = [r["直前12か月件数"] for r in group]
                axis.bar(x, current, color=BASE, width=0.75, zorder=2)
                for i, row in enumerate(group):
                    c, p, delta = row["直近12か月件数"], row["直前12か月件数"], row["件数差"]
                    if delta > 0:
                        axis.bar(i, delta, bottom=p, width=0.75, color=INCREASE, zorder=3)
                    elif delta < 0:
                        axis.bar(i, -delta, bottom=c, width=0.75, facecolor="none",
                                 edgecolor=DECREASE, hatch="////", linewidth=1.1, zorder=3)
                    axis.hlines(p, i - 0.39, i + 0.39, color="#263238", linewidth=1.3, zorder=4)
                    axis.text(i, max(c, p) + 5, f"{c}\n({delta:+d})",
                              ha="center", va="bottom", fontsize=24,
                              color=DECREASE if delta < 0 else "#263238")
                axis.set_ylim(0, limits[panel])
                axis.set_yticks(range(0, limits[panel] + 1, 50))
                axis.tick_params(axis="y", labelsize=13)
                axis.set_xticks(x, [f"{r['順位']}. {r['語句']}" for r in group],
                                rotation=50, ha="right", fontsize=21)
                axis.set_ylabel("言及論文数(件)", fontsize=14)
                axis.set_title(f"{group[0]['順位']}〜{group[-1]['順位']}位", loc="left", fontsize=24)
                axis.grid(axis="y", alpha=0.22, zorder=0)
                axis.spines[["top", "right"]].set_visible(False)
            figure.suptitle(
                f"{category}の2-gram 件数TOP{len(rows)}\n"
                f"直近 {windows[0][0]}〜{windows[0][-1]}: {totals[0]:,}論文 / "
                f"直前 {windows[1][0]}〜{windows[1][-1]}: {totals[1]:,}論文\n"
                "上の数字は直近件数、括弧内は前年比の件数差。全段で同じ件数を同じ高さに表示。",
                fontsize=29)
            figure.legend(handles=[Patch(facecolor=BASE, label="直近の件数"),
                                   Patch(facecolor=INCREASE, label="前年から増えた部分"),
                                   Patch(facecolor="none", edgecolor=DECREASE, hatch="////", label="前年から減った部分"),
                                   Line2D([0], [0], color="#263238", linewidth=1.3, label="直前の件数")],
                          loc="outside lower center", ncol=4, fontsize=30)
            figure.savefig(output / "selected_changes.png", dpi=180)
        finally:
            plt.close(figure)


def plot_corpus_volume(counts, output, category):
    import matplotlib
    from matplotlib import pyplot as plt

    months = sorted(counts)
    with matplotlib.rc_context({"font.family": [japanese_font()], "axes.unicode_minus": False}):
        figure, axis = plt.subplots(figsize=(12, 4.5), layout="constrained")
        try:
            axis.bar(months, [counts[m] for m in months], color="#438b88")
            axis.set_ylabel("月別の投稿論文数")
            axis.set_xticks(range(0, len(months), 6), months[::6], rotation=45)
            axis.grid(axis="y", alpha=0.2)
            axis.set_xlabel("初回投稿月")
            scope = f"主分類{category}"
            if category in CONTROL_CATEGORIES:
                scope += "、題名・要旨の制御系語句で除外"
            axis.set_title(f"分析対象の論文数: {scope}\n{months[0]}〜{months[-1]}")
            figure.savefig(output / "corpus_volume.png", dpi=180)
        finally:
            plt.close(figure)
