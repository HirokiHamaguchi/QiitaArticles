"""Show semismooth Newton iterates in the style of qnlab's newton_failure.py."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


OUTPUT_PATH = Path(__file__).resolve().with_name("Semismooth-Newton.png")
X0 = 0.9


def f(x: np.ndarray) -> np.ndarray:
    a = np.where(x < 0, 1.5, 1.0)
    return a * (np.abs(x) - np.log1p(np.abs(x)))


def main() -> None:
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "axes.titlesize": 20,
        "axes.labelsize": 20,
        "legend.fontsize": 16,
    })

    xs = [X0]
    # The factor a cancels in f'(x)/f''(x) on either side of zero.
    for _ in range(7):
        xs.append(-xs[-1] * abs(xs[-1]))

    values = f(np.array(xs))
    x = np.linspace(-1.2 * X0, 1.2 * X0, 401)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, f(x), label=r"$f(x)=a(x)(|x|-\log(1+|x|))$")
    ax.set(title=rf"Graph of $f(x)$ with $x_0={X0}$", xlabel="$x$", ylabel="$f(x)$")
    ax.grid(True)
    ax.scatter(xs, values, color="red", label="Newton steps")
    for i in range(len(xs) - 1):
        ax.annotate(
            "",
            xy=(xs[i + 1], values[i + 1]),
            xytext=(xs[i], values[i]),
            arrowprops={
                "arrowstyle": "->",
                "color": "red",
                "lw": 1.5,
                "mutation_scale": min(30, 250 * abs(xs[i])),
            },
        )
    ax.legend(loc="upper center")
    fig.tight_layout()
    fig.savefig(OUTPUT_PATH, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
