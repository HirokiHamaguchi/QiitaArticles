"""Reproduce the middle surface of qnlab's quasi_newton/pd.py without text."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg


OUTPUT_PATH = Path(__file__).resolve().with_name("Saddle-Point.png")


def main() -> None:
    coordinates = np.linspace(-2.5, 2.5, 50)
    x, y = np.meshgrid(coordinates, coordinates)
    points = np.stack([x, y], axis=-1)
    hessians = [
        np.array([[2.0, 0.4], [0.4, 1.2]]),
        np.array([[2.5, 0.0], [0.0, -2.5]]),
        np.array([[-2.0, -0.3], [-0.3, -1.0]]),
    ]
    surfaces = [
        0.5 * np.einsum("...i,ij,...j", points, hessian, points)
        for hessian in hessians
    ]

    fig = plt.figure(figsize=(5, 5), dpi=220, facecolor="white")
    ax = fig.add_subplot(projection="3d")
    # Keep the original three-panel color range to preserve the middle panel's colors.
    # https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.plot_surface.html
    ax.plot_surface(
        x,
        y,
        surfaces[1],
        linewidth=0,
        antialiased=True,
        cmap="viridis",
        vmin=min(surface.min() for surface in surfaces),
        vmax=max(surface.max() for surface in surfaces),
        zsort="min",
    )
    # Draw the saddle-point marker above the surface so it remains fully visible.
    ax.plot(
        [0], [0], [0],
        marker="*",
        markersize=18,
        markerfacecolor="gold",
        markeredgewidth=0,
        zorder=10,
    )
    ax.set_axis_off()
    ax.view_init(elev=30, azim=-60)
    fig.tight_layout(pad=0)
    # A 3D axes' tight bbox includes empty space; crop to rendered pixels instead.
    # https://matplotlib.org/stable/api/backend_agg_api.html
    canvas = FigureCanvasAgg(fig)
    canvas.draw()
    pixels = np.asarray(canvas.buffer_rgba())
    rows, columns = np.nonzero(np.any(pixels[..., :3] != 255, axis=-1))
    padding = 2
    top = max(0, int(rows.min()) - padding)
    bottom = min(pixels.shape[0], int(rows.max()) + padding + 1)
    left = max(0, int(columns.min()) - padding)
    right = min(pixels.shape[1], int(columns.max()) + padding + 1)
    plt.imsave(OUTPUT_PATH, pixels[top:bottom, left:right], dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    main()
