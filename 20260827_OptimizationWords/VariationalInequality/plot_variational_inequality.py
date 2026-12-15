"""Plot a variational inequality and its natural map on the unit ball."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle


OUTPUT_PATH = Path(__file__).resolve().with_name(
    "Variational-Inequality-Natural-Map.png"
)
SUPTITLE_FONT_SIZE = 40
TITLE_FONT_SIZE = 30
LABEL_FONT_SIZE = 40
TICK_FONT_SIZE = 25


def project_unit_ball(points: np.ndarray) -> np.ndarray:
    """Project points stored along the final axis onto the unit ball."""
    norms = np.linalg.norm(points, axis=-1, keepdims=True)
    return points / np.maximum(1.0, norms)


def main() -> None:
    plt.rcParams.update({
        "text.usetex": True,
        "text.latex.preamble": r"\usepackage{amsmath,amssymb}",
        "font.family": "serif",
        "font.serif": ["Computer Modern Roman"],
        "font.size": 20,
        "axes.labelsize": LABEL_FONT_SIZE,
        "axes.titlesize": TITLE_FONT_SIZE,
        "xtick.labelsize": TICK_FONT_SIZE,
        "ytick.labelsize": TICK_FONT_SIZE,
    })

    # Adapted from the reading seminar's 3rd/nat_and_nor.py.
    # F(x) = x - a has its VI solution at the projection of a, not at a.
    a = np.array([1.55, 0.55])
    solution = project_unit_ball(a)
    xlim = (-1.35, 1.85)
    ylim = (-1.35, 1.35)
    grid_x, grid_y = np.meshgrid(
        np.linspace(*xlim, 9), np.linspace(*ylim, 7)
    )
    points = np.stack([grid_x, grid_y], axis=-1)

    negative_flow = a - points
    # x - F(x) = a, so the negative natural map is P_K(a) - x.
    negative_natural_map = project_unit_ball(a) - points
    fields = [negative_flow, negative_natural_map]
    titles = [
        "Negative flow\n" r"$-F(x)=a-x$",
        "Natural map\n"
        r"$-F_K^{\mathrm{nat}}(v)=\Pi_K(v-F(v))-v$",
    ]
    colors = plt.get_cmap("tab10").colors
    fig, axes = plt.subplots(1, 2, figsize=(14, 8))
    fig.suptitle(
        r"Example: $K=\{x\mid\Vert x\Vert\leq 1\}$, $F(x)=x-a$",
        y=0.99,
        fontsize=SUPTITLE_FONT_SIZE,
    )

    for ax, field, title, color in zip(
        axes, fields, titles, [colors[0], colors[2]], strict=True
    ):
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)
        ax.set_aspect("equal", adjustable="box")
        ax.add_patch(Circle((0, 0), 1, fill=False, lw=2.2, color="black"))
        ax.grid(True, alpha=0.25)
        ax.set_xlabel(r"$x_1$")
        ax.set_ylabel(r"$x_2$")
        ax.quiver(
            grid_x,
            grid_y,
            field[..., 0],
            field[..., 1],
            angles="xy",
            scale_units="xy",
            width=0.0064,
            headwidth=4.8,
            headlength=6.0,
            headaxislength=5.0,
            color=color,
            alpha=0.95,
        )
        ax.plot(a[0], a[1], marker="*", ms=14, color="gold", zorder=5)
        ax.plot(
            solution[0], solution[1], "o", ms=8, color=colors[3], zorder=6
        )
        ax.set_title(title, fontsize=TITLE_FONT_SIZE)

    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(OUTPUT_PATH, dpi=220, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
