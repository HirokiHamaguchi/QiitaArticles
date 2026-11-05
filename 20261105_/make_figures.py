"""Plot concrete examples for Variational Analysis, Chapter 6."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import Circle
import numpy as np


FIGURES = Path(__file__).resolve().parent / "figs"
TANGENT = "#0072BD"
NORMAL = "#D95319"


def axes(ax: Axes, xlim=(-1.6, 1.6), ylim=(-1.6, 1.6)) -> None:
    """Keep coordinate axes unobtrusive; each cone has its vertex at zero."""
    ax.set(xlim=xlim, ylim=ylim, aspect="equal")
    ax.set_axis_off()
    style = {"arrowstyle": "->", "color": "0.5", "lw": 0.7}
    ax.annotate("", (xlim[1], 0), (xlim[0], 0), arrowprops=style)
    ax.annotate("", (0, ylim[1]), (0, ylim[0]), arrowprops=style)


def arrow(ax: Axes, start, end, color="black", width=1.7) -> None:
    ax.annotate(
        "", end, start,
        arrowprops={"arrowstyle": "-|>", "color": color, "lw": width},
    )


def save(fig: Figure, name: str) -> None:
    fig.savefig(FIGURES / f"{name}.png", dpi=220, bbox_inches="tight")
    svg = FIGURES / f"{name}.svg"
    fig.savefig(svg, bbox_inches="tight")
    # Matplotlib emits trailing spaces in SVG; keep regeneration hook-clean.
    svg.write_text(
        "\n".join(line.rstrip() for line in svg.read_text(encoding="utf-8").splitlines())
        + "\n", encoding="utf-8",
    )
    plt.close(fig)


def disk_tangent() -> None:
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3.2))
    axes(left)
    left.add_patch(Circle((0, 0), 1, fc="0.94", ec="black", lw=1.4))
    left.plot(1, 0, "ko", ms=4)
    left.text(-0.5, 0.3, r"$C$", fontsize=19)
    left.text(1.02, -0.25, r"$\bar x$", fontsize=17)
    arrow(left, (1, 0), (1, 1.25), TANGENT)
    left.text(1.12, 0.65, r"$w$", color=TANGENT)
    axes(right)
    right.fill([-1.6, 0, 0, -1.6], [-1.6, -1.6, 1.6, 1.6],
               color=TANGENT, alpha=0.09)
    right.plot([0, 0], [-1.6, 1.6], color=TANGENT, lw=1.5)
    right.text(-1.1, 0.65, r"$T_C(\bar x)$", color=TANGENT)
    arrow(right, (0, 0), (1.45, 0), NORMAL, 2.2)
    right.text(0.45, 0.25, r"$N_C(\bar x)$", color=NORMAL)
    right.plot(0, 0, "ko", ms=3)
    right.text(0.08, -0.25, r"$0$")
    fig.subplots_adjust(wspace=0.35)
    save(fig, "disk_tangent")


def magnification() -> None:
    fig, panels = plt.subplots(1, 3, figsize=(8, 2.7))
    u = np.linspace(-1.5, 1.5, 400)
    for ax, t, label in zip(panels, (1, 0.25, 0.0625),
                            (r"$t=1$", r"$t=1/4$", r"$t=1/16$")):
        axes(ax, (-1.65, 1.65), (-0.3, 2.6))
        v = t * u**2
        ax.fill_between(u, v, 2.6, color="0.94")
        ax.plot(u, v, "k", lw=1.4)
        ax.text(0.5, 1.04, label, transform=ax.transAxes, ha="center")
        ax.text(1.5, -0.25, r"$u$")
        ax.text(0.1, 2.4, r"$v$")
    save(fig, "magnification")


def irregular_corner() -> None:
    fig, panels = plt.subplots(2, 2, figsize=(6, 5.8))
    for ax in panels.flat:
        axes(ax)
    ax = panels[0, 0]
    ax.fill([-1.6, 1.6, 1.6, 0, 0, -1.6],
            [1.6, 1.6, -1.6, -1.6, 0, 0], color="0.93")
    ax.plot([-1.6, 0, 0], [0, 0, -1.6], "k", lw=1.5)
    ax.text(0.5, 1.04, r"$C=T_C(0)$", transform=ax.transAxes, ha="center")
    ax.plot(0, 0, "ko", ms=3)
    ax = panels[0, 1]
    ax.fill([0, 1.6, 1.6, 0], [0, 0, 1.6, 1.6],
            color=TANGENT, alpha=0.09)
    ax.plot([0, 0, 1.6], [1.6, 0, 0], color=TANGENT, lw=1.5)
    ax.text(0.5, 1.04, r"$\widehat T_C(0)$", transform=ax.transAxes,
            ha="center", color=TANGENT)
    ax = panels[1, 0]
    ax.plot(0, 0, "o", color=NORMAL, ms=5)
    ax.text(0.5, 1.04, r"$\widehat N_C(0)=\{0\}$", transform=ax.transAxes,
            ha="center", color=NORMAL)
    ax = panels[1, 1]
    arrow(ax, (0, 0), (-1.5, 0), NORMAL, 2)
    arrow(ax, (0, 0), (0, -1.5), NORMAL, 2)
    ax.plot(0, 0, "o", color=NORMAL, ms=3)
    ax.text(0.5, 1.04, r"$N_C(0)$", transform=ax.transAxes,
            ha="center", color=NORMAL)
    fig.subplots_adjust(wspace=0.24, hspace=0.35)
    save(fig, "irregular_corner")


def projection() -> None:
    fig, ax = plt.subplots(figsize=(4.7, 3))
    ax.set(xlim=(-1.2, 2.65), ylim=(-1.2, 1.25), aspect="equal")
    ax.set_axis_off()
    ax.add_patch(Circle((0, 0), 1, fc="0.95", ec="black", lw=1.4))
    ax.add_patch(Circle((1.8, 0), 0.8, fill=False, ec="0.5",
                        lw=1, linestyle="--"))
    arrow(ax, (1, 0), (1.8, 0), NORMAL)
    ax.plot([1, 1.8], [0, 0], "ko", ms=4)
    ax.text(-0.5, 0.3, r"$C$", fontsize=19)
    ax.text(0.8, -0.25, r"$\bar x$")
    ax.text(1.77, 0.18, r"$z$")
    ax.text(1.13, 0.2, r"$z-\bar x$", color=NORMAL)
    save(fig, "projection")


def intersection() -> None:
    fig, ax = plt.subplots(figsize=(4.5, 3.7))
    axes(ax, (-1.6, 1.6), (-1.6, 1.6))
    x = np.linspace(-1.2, 1.2, 400)
    ax.fill_between(x, x**2, 1.6, color=TANGENT, alpha=0.08)
    ax.fill_between(x, -1.6, -x**2, color=NORMAL, alpha=0.08)
    ax.plot(x, x**2, color=TANGENT, lw=1.5)
    ax.plot(x, -x**2, color=NORMAL, lw=1.5)
    ax.plot([-1.45, 1.45], [0, 0], "k--", lw=1)
    ax.plot(0, 0, "ko", ms=4)
    ax.text(-0.3, 1.15, r"$C_1$", color=TANGENT)
    ax.text(-0.3, -1.3, r"$C_2$", color=NORMAL)
    ax.text(0.1, 0.15, r"$0$")
    save(fig, "intersection")


def polyhedron() -> None:
    fig, panels = plt.subplots(1, 3, figsize=(8, 2.8))
    ax = panels[0]
    axes(ax, (-0.4, 1.4), (-0.4, 1.4))
    ax.fill([0, 1, 0], [0, 0, 1], fc="0.94", ec="black", lw=1.4)
    ax.plot(0, 1, "ko", ms=4)
    ax.text(0.08, 1.08, r"$\bar x=(0,1)$", fontsize=14)
    ax.text(0.25, 0.3, r"$C$", fontsize=18)
    ax = panels[1]
    axes(ax)
    ax.fill([0, 0, 1.6], [0, -1.6, -1.6], color=TANGENT, alpha=0.09)
    arrow(ax, (0, 0), (0, -1.5), TANGENT)
    arrow(ax, (0, 0), (1.5, -1.5), TANGENT)
    ax.text(0.12, 0.7, r"$T_C(\bar x)$", color=TANGENT)
    ax = panels[2]
    axes(ax)
    ax.fill([0, -1.6, -1.6, 1.6], [0, 0, 1.6, 1.6],
            color=NORMAL, alpha=0.09)
    arrow(ax, (0, 0), (-1.5, 0), NORMAL)
    arrow(ax, (0, 0), (1.5, 1.5), NORMAL)
    ax.text(-1.35, 0.85, r"$N_C(\bar x)$", color=NORMAL)
    fig.subplots_adjust(wspace=0.3)
    save(fig, "polyhedron")


def main() -> None:
    FIGURES.mkdir(exist_ok=True)
    # Mathtext keeps mathematical labels consistent without an external TeX run.
    # https://matplotlib.org/3.11.1/users/explain/text/mathtext.html
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm",
                         "font.size": 16, "svg.fonttype": "path"})
    for draw in (disk_tangent, magnification, irregular_corner, projection,
                 intersection, polyhedron):
        draw()


if __name__ == "__main__":
    main()
