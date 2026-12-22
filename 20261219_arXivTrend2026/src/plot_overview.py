"""Monthly volume and TOP100 counts with overlaid year-on-year differences.

Public API: https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html
Layout: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html
"""

import math

from .analysis_config import CONTROL_CATEGORIES


FONT_FAMILIES = ("Yu Gothic", "Meiryo", "Noto Sans CJK JP", "IPAexGothic", "MS Gothic")
# A pale tint keeps the standard blue increase segment distinct from the base.
BASE = "#C7DDEC"
INCREASE = "tab:blue"
DECREASE = "tab:orange"


def japanese_font():
    from matplotlib import font_manager

    available = set(font_manager.get_font_names())
    for family in FONT_FAMILIES:
        if family in available:
            return family
    raise RuntimeError("日本語フォントが見つかりません。FONT_FAMILIESに既存フォントを指定してください")


def plot_selected(rows, windows, output, category, *, mobile=False):
    import matplotlib
    from matplotlib import pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    family = japanese_font()
    # Keep the full report and add a narrower, three-row figure for the article.
    if mobile:
        rows = rows[:30]
    terms_per_row = 10 if mobile else 25
    groups = [rows[start:start + terms_per_row]
              for start in range(0, len(rows), terms_per_row)]
    # Proportional axes heights preserve the same physical height per paper.
    # Reserve a fixed count margin for the count labels.
    limits = [50 * math.ceil((max(max(r["直近12か月件数"], r["直前12か月件数"])
                                 for r in group) + 50) / 50) for group in groups]
    with matplotlib.rc_context({"font.family": [family], "axes.unicode_minus": False}):
        figure, axes = plt.subplots(len(groups), 1, figsize=(10, 21) if mobile else (28, 24), height_ratios=limits,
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
                    axis.text(i, max(c, p) + 5, f"{c}",
                              ha="center", va="bottom", fontsize=25,
                              color=DECREASE if delta < 0 else "#263238")
                axis.set_ylim(0, limits[panel])
                axis.set_yticks(range(0, limits[panel] + 1, 50))
                axis.tick_params(axis="y", labelsize=20)
                axis.set_xticks(x, [f"{r['順位']}. {r['語句']}" for r in group],
                                rotation=50, ha="right", fontsize=20)
                axis.set_ylabel("言及論文数(件)", fontsize=20)
                axis.grid(axis="y", alpha=0.22, zorder=0)
                axis.spines[["top", "right"]].set_visible(False)
            scope = {"math.OC": "連続最適化(math.OC)", "cs.DS": "離散最適化(cs.DS)"}[category]
            scope += " (制御系は除外)" if category in CONTROL_CATEGORIES else ""
            figure.suptitle(
                f"{scope}の2-gram件数 TOP{len(rows)}\n"
                f"対象期間 {windows[0][0]}〜{windows[0][-1]} / "
                f"前年同期 {windows[1][0]}〜{windows[1][-1]}",
                fontsize=24 if mobile else 35)
            figure.legend(handles=[Patch(facecolor=BASE, label="対象期間の件数"),
                                   Patch(facecolor=INCREASE, label="前年から増えた部分"),
                                   Patch(facecolor="none", edgecolor=DECREASE, hatch="////", label="前年から減った部分"),
                                   Line2D([0], [0], color="#263238", linewidth=1.3, label="前年同期の件数")],
                          loc="outside lower center", ncols=2 if mobile else 4,
                          fontsize=18 if mobile else 35)
            filename = "selected_changes_top30.png" if mobile else "selected_changes.png"
            figure.savefig(output / filename, dpi=180)
        finally:
            plt.close(figure)


def plot_corpus_volume(counts, output, category):
    import matplotlib
    from matplotlib import pyplot as plt

    months = sorted(counts)
    with matplotlib.rc_context({"font.family": [japanese_font()], "axes.unicode_minus": False}):
        figure, axis = plt.subplots(figsize=(12, 4.5), layout="constrained")
        try:
            axis.bar(months, [counts[m] for m in months], color=INCREASE)
            axis.set_ylabel("月別の投稿論文数")
            axis.set_xticks(range(0, len(months), 6), months[::6], rotation=45)
            axis.grid(axis="y", alpha=0.2)
            axis.set_xlabel("初回投稿月")
            scope = {"math.OC": "連続最適化(math.OC)", "cs.DS": "離散最適化(cs.DS)"}[category]
            scope += ", 制御系は除外" if category in CONTROL_CATEGORIES else ""
            axis.set_title(f"投稿論文数の推移 ({scope})")
            axis.title.set_fontsize(axis.title.get_fontsize() * 2)
            # Scale labels and tick text from their existing sizes together.
            for label in [axis.xaxis.label, axis.yaxis.label,
                          *axis.get_xticklabels(), *axis.get_yticklabels()]:
                label.set_fontsize(label.get_fontsize() * 1.5)
            figure.savefig(output / "corpus_volume.png", dpi=180)
        finally:
            plt.close(figure)
