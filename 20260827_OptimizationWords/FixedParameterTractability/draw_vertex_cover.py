import os

# Save images beside this script regardless of the launch directory.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.patches import Circle
from itertools import combinations

E = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5), (1, 6)]
# Vertex 2 is the center; the other vertices form a regular hexagon.
# Keep the same positions in every candidate so selections are easy to compare.
P = [
    (-np.sqrt(3) / 2, 0.5),
    (0, 0),
    (np.sqrt(3) / 2, 0.5),
    (-np.sqrt(3) / 2, -0.5),
    (0, -1),
    (np.sqrt(3) / 2, -0.5),
    (0, 1),
]
# Relabel without changing the drawing or edge order: the unique cover becomes
# {1, 2, 4}, appearing in row 3, column 3 of the exhaustive grid (off center).
vertex_order = (0, 1, 3, 2, 5, 4, 6)
new_index = {old: new for new, old in enumerate(vertex_order)}
E = [(new_index[a], new_index[b]) for a, b in E]
P = [P[old] for old in vertex_order]
colors = plt.get_cmap("tab10").colors
blue = colors[0]
orange = colors[1]
green = colors[2]

def graph(ax, x, y, s, c, focus=None):
    selected_color = green if all(a in c or b in c for a, b in E) else blue
    pts = [(x + a * s, y + b * s) for a, b in P]
    for a, b in E:
        ax.plot(
            [pts[a][0], pts[b][0]],
            [pts[a][1], pts[b][1]],
            color="black" if (a, b) == focus else selected_color if a in c or b in c else orange,
            lw=3.5 if (a, b) == focus else 1.3,
            zorder=3,
        )
    for i, (a, b) in enumerate(pts):
        ax.add_patch(
            Circle(
                (a, b),
                0.20 * s,
                fc=selected_color if i in c else "white",
                ec=selected_color if i in c else "black",
                lw=1,
                zorder=4,
            )
        )


def base(w, h):
    fig, ax = plt.subplots(figsize=(w, h), dpi=220, facecolor="white")
    fig.subplots_adjust(left=0.015, right=0.985, top=0.99, bottom=0.01)
    ax.set(xlim=(0, w), ylim=(0, h), aspect="equal")
    ax.axis("off")
    return fig, ax


def save_image(fig, filename):
    # Crop rendered content because the hidden axes still reserve empty margins.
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
    plt.imsave(filename, pixels[top:bottom, left:right], dpi=220)
    plt.close(fig)


fig, ax = base(11.4, 7)
for i, cc in enumerate(combinations(range(7), 3)):
    r, col = divmod(i, 7)
    x = 0.9 + 1.6 * col
    y = 6.3 - r * 1.4
    c = set(cc)
    graph(ax, x, y, 0.51, c)
save_image(fig, "vertex_cover_exhaustive.png")
fig, ax = base(12.8, 7.2)
nodes = []


def build(c, d, i):
    u = [e for e in E if not c.intersection(e)]
    x = (i + 0.5) * 12.8 / 2**d
    y = 6.45 - d * 1.8
    nodes.append((c, d, i, x, y, u))
    if d < 3 and u:
        for j, v in enumerate(u[0]):
            build(c | {v}, d + 1, i * 2 + j)


build(set(), 0, 0)
lookup = {(d, i): (x, y, c) for c, d, i, x, y, u in nodes}
for c, d, i, x, y, u in nodes:
    if d:
        px, py, pc = lookup[d - 1, i // 2]
        ax.annotate(
            "",
            xy=(x, y + 0.69),
            xytext=(px, py - 0.69),
            arrowprops=dict(
                arrowstyle="-|>", lw=1.2, color="black", shrinkA=0, shrinkB=0
            ),
        )
for c, d, i, x, y, u in nodes:
    graph(ax, x, y, 0.52, c, u[0] if u and d < 3 else None)
save_image(fig, "vertex_cover_branching.png")
