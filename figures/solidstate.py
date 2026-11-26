"""Глава 14: рисунки к физике твёрдого тела."""
import numpy as np
from matplotlib.patches import Rectangle
from scipy.integrate import quad

import common as cm


def fermi_gas():
    fig, (ax1, ax2) = cm.subplots(1, 2, width=0.86 * cm.TEXTWIDTH, height=2.35)
    eps = np.linspace(0, 2, 601)

    ax1.plot(eps, np.sqrt(eps), color=cm.INK, lw=1.2)
    ax1.fill_between(eps[eps <= 1], np.sqrt(eps[eps <= 1]),
                     color=cm.BLUE_LIGHT, lw=0)
    ax1.axvline(1, color=cm.INK2, ls="--", lw=0.8)
    ax1.set_xlim(0, 2)
    ax1.set_ylim(0, 1.55)
    ax1.set_xticks([0, 1, 2], ["0", r"$\varepsilon_\mathrm{F}$", r"$2\varepsilon_\mathrm{F}$"])
    ax1.set_yticks([])
    ax1.set_xlabel(r"$\varepsilon$")
    ax1.set_ylabel(r"$g(\varepsilon)$")
    ax1.text(0.03, 0.94, "а", transform=ax1.transAxes, fontsize=10, va="top")

    ax2.plot([0, 1, 1, 2], [1, 1, 0, 0], color=cm.INK2, ls="--", lw=0.9,
             label=r"$T=0$")
    for t, col in ((0.15, cm.BLUE), (0.30, cm.ORANGE)):
        f = 1 / (np.exp((eps - 1) / t) + 1)
        ax2.plot(eps, f, color=col,
                 label=(r"$kT=%g\,\varepsilon_\mathrm{F}$" % t).replace(".", "{,}"))
    ax2.set_xlim(0, 2)
    ax2.set_ylim(0, 1.08)
    ax2.set_xticks([0, 1, 2], ["0", r"$\varepsilon_\mathrm{F}$", r"$2\varepsilon_\mathrm{F}$"])
    ax2.set_yticks([0, 0.5, 1], ["0", "1/2", "1"])
    ax2.set_xlabel(r"$\varepsilon$")
    ax2.set_ylabel(r"$f(\varepsilon)$")
    ax2.legend(loc="upper right")
    ax2.text(0.03, 0.94, "б", transform=ax2.transAxes, fontsize=10, va="top")
    fig.tight_layout(w_pad=1.6)
    cm.save(fig, "fermi-gas")


def energy_bands():
    fig, ax = cm.subplots(width=0.86 * cm.TEXTWIDTH, height=2.8)
    d = np.linspace(1.0, 5.0, 400)

    levels = [
        (0.9, 0.05, 0.10, "1s"),
        (2.7, 0.10, 0.45, "2s"),
        (3.35, 0.12, 0.65, "2p"),
    ]
    for center, w0, w1, label in levels:
        width = w0 + w1 * np.exp(-(d - 1.0) / 1.5)
        ax.fill_between(d, center - width / 2, center + width / 2,
                        color=cm.BLUE_LIGHT, lw=0)
        ax.plot(d, center - width / 2, color=cm.BLUE, lw=0.7)
        ax.plot(d, center + width / 2, color=cm.BLUE, lw=0.7)
        ax.text(4.98, center, label, va="center", ha="right", fontsize=9,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.0))

    ax.set_xlim(5.1, 1.0)
    ax.set_ylim(0.3, 4.0)
    ax.set_xlabel("межатомное расстояние")
    ax.set_ylabel("энергия")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.axvline(1.25, color=cm.INK2, ls=":", lw=0.8)
    ax.text(1.35, 0.45, "кристалл", color=cm.INK2, fontsize=8)
    ax.text(4.4, 3.75, "изолированные\nатомы", color=cm.INK2, fontsize=8,
            ha="left", va="top")
    fig.tight_layout()
    cm.save(fig, "energy-bands")


def band_classification():
    fig, axes = cm.subplots(1, 3, width=0.9 * cm.TEXTWIDTH, height=2.55)
    names = ["металл", "полупроводник", "диэлектрик"]

    for ax, name, gap in zip(axes, names, (0.0, 0.16, 0.42)):
        ax.set_xlim(0, 1.12)
        ax.set_ylim(0, 1)
        ax.axis("off")
        ax.set_title(name, fontsize=9)
        if gap == 0:
            ax.add_patch(Rectangle((0.06, 0.10), 0.84, 0.80,
                                   facecolor="white", edgecolor=cm.INK2, lw=0.7))
            ax.add_patch(Rectangle((0.06, 0.10), 0.84, 0.34,
                                   facecolor=cm.BLUE_LIGHT, edgecolor="none"))
            ax.plot([0.06, 0.90], [0.44, 0.44], color=cm.BLUE, lw=0.8)
            for x in np.linspace(0.16, 0.80, 5):
                ax.plot(x, 0.38, "o", ms=3, color=cm.BLUE)
            ax.text(0.48, 0.26, "заполнена\nчастично", ha="center", va="center",
                    fontsize=7)
            ax.text(0.48, 0.80, "зона проводимости", ha="center", va="center",
                    fontsize=7)
        else:
            top_v = 0.38
            bottom_c = top_v + gap
            ax.add_patch(Rectangle((0.06, 0.10), 0.84, top_v - 0.10,
                                   facecolor=cm.BLUE_LIGHT, edgecolor=cm.INK2, lw=0.7))
            ax.add_patch(Rectangle((0.06, bottom_c), 0.84, 0.95 - bottom_c,
                                   facecolor="white", edgecolor=cm.INK2, lw=0.7))
            ax.annotate("", xy=(0.93, top_v), xytext=(0.93, bottom_c),
                        arrowprops=dict(arrowstyle="<->", color=cm.INK2, lw=0.7))
            ax.text(0.955, (top_v + bottom_c) / 2, r"$E_g$", rotation=90,
                    va="center", ha="left", fontsize=8)
            for x in np.linspace(0.16, 0.80, 5):
                ax.plot(x, 0.18, "o", ms=3, color=cm.BLUE)
            ax.text(0.48, 0.24, "валентная зона", ha="center", va="center",
                    fontsize=7)
            ax.text(0.48, (bottom_c + 0.95) / 2, "зона проводимости",
                    ha="center", va="center", fontsize=7)

    fig.tight_layout(w_pad=1.2)
    cm.save(fig, "band-classification")


def bloch_dispersion():
    fig, (ax1, ax2) = cm.subplots(1, 2, width=0.9 * cm.TEXTWIDTH, height=2.6)
    a = 1.0
    kb = np.pi / a
    gap = 0.35

    band = 0.25 * kb ** 2 + gap
    # расширенная зона
    for n in (-1, 0, 1):
        k = np.linspace(n * 2 * kb - kb, n * 2 * kb + kb, 300)
        e = abs(n) * band + 0.25 * (k - n * 2 * kb) ** 2
        ax1.plot(k, e, color=cm.BLUE, lw=1.3)
    for x in (-3 * kb, -kb, kb, 3 * kb):
        ax1.axvline(x, color=cm.MUTED, ls=":", lw=0.7)
    ax1.set_xlim(-3.1 * kb, 3.1 * kb)
    ax1.set_ylim(0, 5.9)
    ax1.set_xticks([-2 * kb, 0, 2 * kb], [r"$-\frac{2\pi}{a}$", "0", r"$\frac{2\pi}{a}$"])
    ax1.set_yticks([])
    ax1.set_xlabel(r"$k$")
    ax1.set_ylabel(r"$\varepsilon$")
    ax1.text(0.03, 0.94, "а", transform=ax1.transAxes, fontsize=10, va="top")

    band = 0.25 * kb ** 2 + gap
    # приведённая зона
    for n in range(2):
        ax2.axhspan(n * band + 0.25 * kb ** 2, (n + 1) * band,
                    color=cm.ORANGE_LIGHT, lw=0, zorder=0)
    for n in range(2):
        k = np.linspace(0, kb, 200)
        e = n * band + 0.25 * k ** 2
        ax2.plot(k, e, color=cm.BLUE, lw=1.3)
        ax2.plot(-k, e, color=cm.BLUE, lw=1.3)
        ax2.axhline((n + 1) * band, color=cm.MUTED, ls=":", lw=0.7)
    ax2.set_xlim(-kb, kb)
    ax2.set_ylim(0, 5.9)
    ax2.set_xticks([-kb, 0, kb], [r"$-\frac{\pi}{a}$", "0", r"$\frac{\pi}{a}$"])
    ax2.set_yticks([])
    ax2.set_xlabel(r"$k$")
    ax2.set_ylabel(r"$\varepsilon$")
    ax2.text(0.03, 0.94, "б", transform=ax2.transAxes, fontsize=10, va="top")
    fig.tight_layout(w_pad=1.6)
    cm.save(fig, "bloch-dispersion")


def heat_capacity():
    fig, ax = cm.subplots(width=0.82 * cm.TEXTWIDTH, height=2.7)
    t = np.linspace(0.02, 2.0, 400)

    debye = []
    for x in t:
        integral = quad(lambda u: u ** 4 * np.exp(u) / np.expm1(u) ** 2, 0, 1 / x)[0]
        debye.append(3 * x ** 3 * integral)
    debye = np.array(debye)

    theta_e = 0.75
    einstein = (theta_e / t) ** 2 * np.exp(theta_e / t) / np.expm1(theta_e / t) ** 2

    ax.plot(t, debye, color=cm.BLUE, label="Дебай")
    ax.plot(t, einstein, color=cm.ORANGE, ls="--", label="Эйнштейн")
    ax.axhline(1, color=cm.MUTED, lw=0.8, ls=":")
    ax.text(1.75, 1.03, "закон Дюлонга и Пти", color=cm.INK2, fontsize=7, ha="right")
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 1.12)
    ax.set_xlabel(r"$T/\Theta_D$")
    ax.set_ylabel(r"$C_V/(3Nk)$")
    ax.legend(loc="lower right")
    fig.tight_layout()
    cm.save(fig, "heat-capacity")


if __name__ == "__main__":
    fermi_gas()
    energy_bands()
    band_classification()
    bloch_dispersion()
    heat_capacity()
