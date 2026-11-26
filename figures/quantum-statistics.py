"""Глава 12: распределение Ферми — Дирака при фиксированном химическом
потенциале μ и различных температурах."""
import numpy as np

import common as cm


def main():
    # ширина 80% полосы набора — как указано в подписи к рисунку
    fig, ax = cm.subplots(width=0.8 * cm.TEXTWIDTH, height=2.35)
    eps = np.linspace(0, 2, 2001)          # энергия в единицах μ

    ax.plot([0, 1, 1, 2], [1, 1, 0, 0], color=cm.INK2, lw=0.9, ls="--",
            label=r"$T = 0$")
    for t, col in ((0.05, cm.BLUE), (0.15, cm.ORANGE)):
        n = 1 / (np.exp((eps - 1) / t) + 1)
        ax.plot(eps, n, color=col,
                label=(r"$kT = %g\,\mu$" % t).replace(".", "{,}"))

    ax.set_xlim(0, 2)
    ax.set_ylim(0, 1.08)
    ax.set_xticks([0, 1, 2], ["0", r"$\mu$", r"$2\mu$"])
    ax.set_yticks([0, 0.5, 1], ["0", "1/2", "1"])
    ax.set_xlabel(r"$\varepsilon$")
    ax.set_ylabel(r"$\bar n$")
    ax.legend(loc="upper right")
    cm.save(fig, "fermi-dirac-distribution")


if __name__ == "__main__":
    main()
