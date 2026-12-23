from pathlib import Path
from statistics import NormalDist

import matplotlib.patheffects as path_effects
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes


def annotate_area(
    ax: Axes,
    label: str,
    target: tuple[float, float],
    position: tuple[float, float],
    color: str,
) -> None:
    ax.annotate(
        label,
        xy=target,
        xytext=position,
        ha="center",
        color=color,
        arrowprops={"arrowstyle": "->", "color": color, "lw": 1.6},
    )


def plot_power() -> None:
    null = NormalDist()
    alternative = NormalDist(mu=2.5)
    alpha = 0.05
    c = null.inv_cdf(1 - alpha)

    # Include the critical value in both fills so they meet exactly at c.
    x = np.union1d(np.linspace(-3.8, 6.3, 1200), [c])
    ink, blue, orange = "#243449", "#145a98", "#a33c11"
    plt.rcParams.update(
        {
            "font.family": "Meiryo",
            "mathtext.fontset": "cm",
            "font.size": 22.5,
            "text.color": ink,
            "axes.labelcolor": ink,
            "axes.edgecolor": ink,
            "axes.linewidth": 1.5,
        }
    )
    fig, (top, bottom) = plt.subplots(
        2, figsize=(9.5, 6), sharex=True, sharey=True, layout="constrained"
    )
    top.set(xlim=(x[0], x[-1]), ylim=(0, 0.48), xticks=[], yticks=[])

    for ax, dist, label, color, fill in [
        (top, null, r"帰無仮説 $H_0$", blue, "#78b7e8"),
        (bottom, alternative, r"対立仮説 $H_1$", orange, "#ffb47f"),
    ]:
        density = np.array([dist.pdf(t) for t in x])
        ax.spines[["top", "left", "right"]].set_visible(False)
        ax.set_xlabel(r"検定統計量 $X$", loc="right")
        ax.text(x[0], 0.375, label, color=color, weight="bold")
        ax.fill_between(x, density, where=x >= c, color=fill)
        if ax is bottom:
            ax.fill_between(x, density, where=x <= c, color="#c9d1dd")
        ax.plot(x, density, color=color, lw=2.5)
        ax.axvline(c, color=ink, ls="--", lw=1.4)

    for position, label in [
        ((x[0] + c) / 2, r"$H_0$ 棄却せず"),
        (c, r"臨界値 $c$"),
        ((c + x[-1]) / 2, r"$H_0$ 棄却"),
    ]:
        top.text(position, 1.1, label, ha="center", transform=top.get_xaxis_transform())

    annotate_area(
        top,
        "第1種の過誤の確率\n" r"$\simeq$ 有意水準 $\alpha$",
        (c + 0.15, 0.02),
        (4.1, 0.25),
        blue,
    )
    annotate_area(
        bottom, r"第2種の過誤の確率 $\beta$", (c - 0.35, 0.09), (-1.35, 0.23), ink
    )
    annotate_area(bottom, r"検出力  $1-\beta$", (3.0, 0.18), (5.05, 0.25), orange)

    # A thin outline gives regular Meiryo extra weight and preserves CM math italics.
    outline = path_effects.withStroke(linewidth=0.45)
    for ax in (top, bottom):
        for text in [*ax.texts, ax.xaxis.label]:
            text.set_path_effects([outline])
    fig.savefig(Path(__file__).with_name("検定の誤り.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    with plt.rc_context():
        plot_power()


if __name__ == "__main__":
    main()
