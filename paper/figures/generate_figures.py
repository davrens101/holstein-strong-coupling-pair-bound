#!/usr/bin/env python3
"""Generate the proof schematic and exact pair-correlation bound figure."""

from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


HERE = Path(__file__).resolve().parent
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
VERMILLION = "#D55E00"
PURPLE = "#CC79A7"
INK = "#24323D"

plt.rcParams.update(
    {
        "font.family": "DejaVu Serif",
        "mathtext.fontset": "cm",
        "font.size": 9,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.facecolor": "white",
    }
)


def proof_map() -> None:
    fig, ax = plt.subplots(figsize=(7.0, 2.2))
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 2.2)
    ax.axis("off")

    stages = [
        (0.08, "Original\nHolstein model", BLUE),
        (1.49, "Full phonon\nhistory", ORANGE),
        (2.90, "Exact bond\nbound", GREEN),
        (4.31, "Connected\nsupport sum", PURPLE),
        (5.72, "Exponential\npair decay", VERMILLION),
    ]
    width, height, y = 1.17, 0.76, 0.88
    for index, (x, label, color) in enumerate(stages):
        box = FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle="round,pad=0.045,rounding_size=0.08",
            linewidth=1.2,
            edgecolor=color,
            facecolor=color + "18",
        )
        ax.add_patch(box)
        ax.text(
            x + width / 2,
            y + height / 2,
            label,
            ha="center",
            va="center",
            color=INK,
            linespacing=1.25,
        )
        if index < len(stages) - 1:
            ax.add_patch(
                FancyArrowPatch(
                    (x + width + 0.035, y + height / 2),
                    (stages[index + 1][0] - 0.035, y + height / 2),
                    arrowstyle="-|>",
                    mutation_scale=9,
                    linewidth=1.0,
                    color=INK,
                )
            )
    ax.text(
        3.5,
        1.94,
        "Proof route (schematic)",
        ha="center",
        va="center",
        color=INK,
        fontsize=10,
        fontweight="bold",
    )
    fig.savefig(HERE / "proof-map.pdf", bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def pair_bound() -> None:
    distances = list(range(1, 9))
    values = [float(Fraction(240, 59) * Fraction(5, 64) ** d) for d in distances]

    fig, ax = plt.subplots(figsize=(7.0, 3.55))
    ax.plot(
        distances,
        values,
        color=BLUE,
        marker="o",
        markersize=4.5,
        linewidth=1.8,
    )
    ax.set_yscale("log")
    ax.set_xlim(0.7, 8.3)
    ax.set_xticks(distances)
    ax.set_xlabel("Graph distance $d(x,y)$")
    ax.set_ylabel(r"Upper bound on $|\langle\Delta_x^\dagger\Delta_y\rangle|$")
    ax.grid(axis="y", which="major", color="#AAB4BC", linestyle=":", linewidth=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#687783")
    ax.spines["bottom"].set_color("#687783")
    ax.tick_params(colors=INK, length=3)
    ax.yaxis.label.set_color(INK)
    ax.xaxis.label.set_color(INK)
    fig.tight_layout(pad=0.8)
    fig.savefig(HERE / "pair-bound.pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(HERE / "pair-bound.png", dpi=180, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def main() -> None:
    proof_map()
    pair_bound()


if __name__ == "__main__":
    main()
