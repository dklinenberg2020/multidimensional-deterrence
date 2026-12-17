"""Render the stylized examples used in the theory manuscript."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIGURES = Path(__file__).resolve().parent / "figures"
TEAL = "#11665e"
RUST = "#a04627"
INK = "#203143"
MUTED = "#4b5c6b"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "xtick.color": MUTED,
    "ytick.color": MUTED,
})


def save(fig, name):
    fig.savefig(FIGURES / f"{name}.png", dpi=240, bbox_inches="tight", pad_inches=0.07)
    plt.close(fig)


def response_curves():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.15), sharey=True, layout="constrained")
    domain = np.linspace(0.65, 1.60, 250)
    slope_a = 1.2
    for ax, title, slope_b in zip(axes, ["A. The gap closes", "B. The gap widens"], [0.5, 1.1]):
        ax.plot(domain, 1 + slope_a * (domain - 1), color=TEAL, lw=2.2, label="A’s response")
        ax.plot(domain, 1 + (domain - 1) / slope_b, color=RUST, lw=2.2, ls="--", label="B’s response")
        ax.scatter(1, 1, color=INK, s=25, zorder=7, label="Equilibrium")
        ax.set_title(title, loc="left")
        ax.set_xlim(0.73, 1.58)
        ax.set_ylim(0.67, 1.68)
        ax.set_xlabel("Damage suffered by A")
        ax.set_xticks([0.8, 1.0, 1.2, 1.4])
        ax.grid(alpha=0.15)
        ax.set_axisbelow(True)
        gain = slope_a * slope_b
        ax.text(0.05, 0.935, f"Full-round multiplier: {gain:.2f}", transform=ax.transAxes,
                va="top", color=INK, bbox={"facecolor": "white", "edgecolor": "none", "pad": 2})
        x = 1.21
        for _ in range(3):
            y_old = 1 + (x - 1) / slope_b
            y_new = 1 + slope_a * (x - 1)
            x_new = 1 + slope_b * (y_new - 1)
            for start, end in [((x, y_old), (x, y_new)), ((x, y_new), (x_new, y_new))]:
                ax.annotate("", xy=end, xytext=start, arrowprops={
                    "arrowstyle": "->", "color": INK, "lw": 1.2, "shrinkA": 0, "shrinkB": 0,
                }, zorder=6)
            x = x_new
    axes[0].set_ylabel("Damage suffered by B")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=3, frameon=False)
    save(fig, "two-player-response-curves")


def three_actor_feedback():
    fig, loop = plt.subplots(figsize=(5.3, 2.5), layout="constrained")
    loop.set(xlim=(0, 1), ylim=(0, 1))
    loop.set_axis_off()
    points = [(0.15, 0.49), (0.50, 0.85), (0.85, 0.49)]
    for pos, label in zip(points, ["C", "A", "B"]):
        loop.text(*pos, label, ha="center", va="center", fontsize=12, weight="bold",
                  bbox={"boxstyle": "circle,pad=.40", "facecolor": "#e7f1ef", "edgecolor": TEAL})
    for start, end, label_pos in zip(points, points[1:] + points[:1],
                                      [(0.27, 0.75), (0.74, 0.75), (0.50, 0.40)]):
        loop.annotate("", xy=end, xytext=start, arrowprops={
            "arrowstyle": "->", "color": TEAL, "lw": 1.7, "shrinkA": 15, "shrinkB": 15,
        })
        loop.text(*label_pos, "1.1", color=MUTED, ha="center", va="center")
    loop.text(0.50, 0.20, "After A, B, then C move,", ha="center", fontsize=9)
    loop.text(0.50, 0.10, "C’s deviation is 1.331 times as large.", ha="center", fontsize=9, weight="bold")
    save(fig, "three-actor-feedback-loop")


def timing_comparison():
    fig, ax = plt.subplots(figsize=(7.1, 2.75), layout="constrained")
    simultaneous = 0.6 * (np.eye(3) - np.ones((3, 3)))
    sequential = np.eye(3)
    for actor, response in enumerate(simultaneous):
        update = np.eye(3)
        update[actor] = response
        sequential = update @ sequential

    rounds = np.arange(8)
    initial = np.ones(3)
    for matrix, color, marker, line, label in [
        (simultaneous, RUST, "o", "-", "Simultaneous moves"),
        (sequential, TEAL, "s", "--", "Sequential moves: A, B, C"),
    ]:
        deviation = initial.copy()
        gaps = []
        for _ in rounds:
            gaps.append(np.linalg.norm(deviation) / np.linalg.norm(initial))
            deviation = matrix @ deviation
        ax.plot(rounds, gaps, color=color, marker=marker, ls=line, lw=2, label=label)
    ax.set(xlabel="Updates of all three actors", ylabel="Distance from equilibrium\n(initial distance = 1)",
           xticks=rounds, ylim=(0, 4.15))
    ax.grid(axis="y", alpha=0.18)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=False)
    save(fig, "same-equilibrium-different-timing")


def equilibrium_types():
    rounds = np.arange(11)
    cubic_paths = []
    for sign in (-1, 1):
        initial = deviation = 0.3
        path = [1.0]
        for _ in rounds[1:]:
            deviation += sign * 0.5 * deviation**3
            path.append(deviation / initial)
        cubic_paths.append(path)

    contracting = (0.68**rounds, TEAL, "-", "Contracts")
    expanding = (1.14**rounds, RUST, "-", "Expands")
    unit = (np.ones_like(rounds), MUTED, "--", "Identity update")
    panels = [
        ("A. Fully stable", [contracting, (0.85**rounds, TEAL, "-.", "Contracts more slowly")]),
        ("B. Partially stable (saddle)", [contracting, expanding]),
        ("C. Fully unstable (repeller)", [expanding, (1.08**rounds, RUST, "-.", "Expands more slowly")]),
        ("D. Critical · same slope (+1)", [
            (cubic_paths[0], TEAL, "-", "Negative cubic term"),
            unit,
            (cubic_paths[1], RUST, "-.", "Positive cubic term"),
        ]),
        ("E. Critical and unstable", [unit, expanding]),
    ]
    fig, grid = plt.subplots(2, 3, figsize=(7.8, 4.7), layout="constrained")
    axes = grid.ravel()
    for ax, (title, series) in zip(axes, panels):
        ax.set_title(title, loc="left", fontsize=10)
        ax.set(xlim=(0, 10), ylim=(0, 4.0), xticks=[0, 5, 10], yticks=[0, 1, 2, 3, 4])
        ax.grid(axis="y", alpha=0.18)
        ax.set_axisbelow(True)
        for path, color, style, label in series:
            ax.plot(rounds, path, color=color, ls=style, lw=2, label=label)
        ax.legend(loc="upper left", frameon=False, fontsize=8, handlelength=1.7)
    for ax in grid[:, 0]:
        ax.set_ylabel("Deviation from equilibrium")
    for ax in grid[:, 1:].flat:
        ax.tick_params(labelleft=False)
    for ax in grid[1, :2]:
        ax.set_xlabel("Full rounds after the shock")

    key = axes[-1]
    key.set_axis_off()
    key.text(0.08, 0.76, "Reading the paths", fontsize=10, weight="bold", transform=key.transAxes)
    key.text(0.08, 0.62, "1 = initial deviation\n0 = back at equilibrium", fontsize=9,
             linespacing=1.55, va="top", transform=key.transAxes)
    key.text(0.08, 0.30, "Panels A–C and E show\nselected directions of adjustment.", fontsize=8.4,
             color=MUTED, linespacing=1.45, va="top", transform=key.transAxes)
    save(fig, "local-equilibrium-types")


if __name__ == "__main__":
    FIGURES.mkdir(parents=True, exist_ok=True)
    response_curves()
    three_actor_feedback()
    timing_comparison()
    equilibrium_types()
