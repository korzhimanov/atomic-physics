"""Глава 15: рисунки к физике атомного ядра."""
import numpy as np

import common as cm


def nuclear_density():
    fig, ax = cm.subplots(width=0.78 * cm.TEXTWIDTH, height=2.6)
    r = np.linspace(0, 10, 600)
    rho0 = 0.16
    for A, col, label in ((40, cm.BLUE, r"$^{40}$Ca"), (208, cm.ORANGE, r"$^{208}$Pb")):
        R = 1.2 * A ** (1 / 3)
        rho = rho0 / (1 + np.exp((r - R) / 0.5))
        ax.plot(r, rho, color=col, label=label)
        ax.fill_between(r, 0, rho, color=col, alpha=0.12, lw=0)
        ax.plot([0, R, R], [rho0, rho0, 0], color=col, ls=":", lw=0.7)

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 0.19)
    ax.set_xlabel(r"$r$, фм")
    ax.set_ylabel(r"$\rho_N$, фм$^{-3}$")
    ax.set_yticks([0, 0.05, 0.10, 0.15])
    ax.legend(loc="upper right")
    ax.text(0.5, 0.10, r"$\rho_0\approx 0{,}16$ фм$^{-3}$", fontsize=8)
    fig.tight_layout()
    cm.save(fig, "nuclear-density")


def hyperfine():
    fig, ax = cm.subplots(width=0.56 * cm.TEXTWIDTH, height=2.25)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.plot([0.15, 0.60], [0.30, 0.30], color=cm.INK, lw=1.2)
    ax.plot([0.40, 0.85], [0.68, 0.68], color=cm.INK, lw=1.2)
    ax.text(0.10, 0.30, r"$F=0$", ha="right", va="center", fontsize=9)
    ax.text(0.10, 0.68, r"$F=1$", ha="right", va="center", fontsize=9)
    ax.annotate("", xy=(0.72, 0.33), xytext=(0.72, 0.65),
                arrowprops=dict(arrowstyle="-|>", color=cm.C_PHOTON, lw=1.2))
    ax.text(0.75, 0.49, r"$\nu=1420$ МГц", fontsize=8, va="center")
    ax.text(0.75, 0.42, r"$\lambda=21$ см", fontsize=8, va="center")
    ax.text(0.5, 0.05, "основное состояние $1s_{1/2}$", ha="center", fontsize=8,
            color=cm.INK2)
    fig.tight_layout()
    cm.save(fig, "hyperfine-hydrogen")


def binding_energy():
    fig, ax = cm.subplots(width=0.86 * cm.TEXTWIDTH, height=2.8)
    A = np.linspace(2, 250, 1200)
    Z = A / (2 + 0.015 * A ** (2 / 3))
    eb = (15.75 * A - 17.8 * A ** (2 / 3)
          - 0.711 * Z ** 2 / A ** (1 / 3)
          - 23.7 * (A - 2 * Z) ** 2 / A)
    ax.plot(A, eb / A, color=cm.BLUE, lw=1.4, label="формула Вайцзеккера")

    data_A = [4, 12, 16, 40, 56, 62, 84, 120, 208, 238]
    data_E = [7.07, 7.68, 7.98, 8.55, 8.79, 8.79, 8.71, 8.50, 7.87, 7.57]
    ax.plot(data_A, data_E, "o", ms=3.5, color=cm.ORANGE, label="эксперимент")

    ax.axvline(56, color=cm.MUTED, ls=":", lw=0.7)
    ax.annotate("Fe, Ni", xy=(58, 8.55), xytext=(95, 8.15), fontsize=8,
                arrowprops=dict(arrowstyle="->", color=cm.INK2, lw=0.7))
    ax.set_xlim(0, 250)
    ax.set_ylim(0, 9.5)
    ax.set_xlabel(r"массовое число $A$")
    ax.set_ylabel(r"$E_\text{св}/A$, МэВ")
    ax.legend(loc="lower right")
    fig.tight_layout()
    cm.save(fig, "binding-energy")


def mass_parabola():
    fig, ax = cm.subplots(width=0.8 * cm.TEXTWIDTH, height=2.7)
    A = 100
    Z = np.linspace(40, 50, 400)
    N = A - Z
    eb = (15.75 * A - 17.8 * A ** (2 / 3)
          - 0.711 * Z ** 2 / A ** (1 / 3)
          - 23.7 * (A - 2 * Z) ** 2 / A)
    m = Z * 938.783 + N * 939.565 - eb

    pair = 34 / A ** 0.75
    base = m.min() - pair
    for delta, col, label in ((+pair, cm.BLUE, "чётно-чётные"),
                              (-pair, cm.ORANGE, "нечётно-нечётные")):
        mm = m - delta
        ax.plot(Z, mm - base, color=col, label=label)

    ax.set_xlim(41, 47)
    ax.set_ylim(0, 4.6)
    ax.set_xlabel(r"заряд ядра $Z$")
    ax.set_ylabel(r"$M-M_\text{min}$, МэВ")
    ax.set_xticks(range(41, 48))
    ax.annotate("чётно-чётные", xy=(43.7, 0.15), xytext=(44.8, 0.65),
                color=cm.BLUE, fontsize=7,
                arrowprops=dict(arrowstyle="->", color=cm.BLUE, lw=0.6))
    ax.annotate("нечётно-нечётные", xy=(43.9, 2.35), xytext=(44.8, 3.35),
                color=cm.ORANGE, fontsize=7,
                arrowprops=dict(arrowstyle="->", color=cm.ORANGE, lw=0.6))
    ax.axvline(44, color=cm.MUTED, ls=":", lw=0.7)
    ax.text(44.15, 4.15, r"$^{100}$Ru", fontsize=8)
    fig.tight_layout()
    cm.save(fig, "mass-parabola")


def radioactive_decay():
    fig, ax = cm.subplots(width=0.76 * cm.TEXTWIDTH, height=2.6)
    t = np.linspace(0, 5, 500)
    y = np.exp(-t * np.log(2))
    ax.plot(t, y, color=cm.BLUE, lw=1.4)
    ax.plot(t, 1 - t * np.log(2), color=cm.INK2, ls="--", lw=0.8)
    ax.axhline(0.5, color=cm.MUTED, ls=":", lw=0.7)
    ax.axvline(1, color=cm.MUTED, ls=":", lw=0.7)
    ax.plot([1], [0.5], "o", ms=4, color=cm.ORANGE)
    ax.annotate(r"$T_{1/2}$", xy=(1, 0.5), xytext=(1.15, 0.62), fontsize=9)
    ax.annotate(r"$\tau=1/\lambda$", xy=(1 / np.log(2), 0), xytext=(1.6, 0.12),
                fontsize=8, arrowprops=dict(arrowstyle="->", color=cm.INK2, lw=0.7))
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel(r"$t/T_{1/2}$")
    ax.set_ylabel(r"$N/N_0$")
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    fig.tight_layout()
    cm.save(fig, "radioactive-decay")


def alpha_tunneling():
    fig, (ax1, ax2) = cm.subplots(1, 2, width=0.86 * cm.TEXTWIDTH, height=2.5)
    R = 7.0
    r = np.linspace(0.1, 35, 800)
    U = np.where(r < R, -32.0, 144.0 / r)

    ax1.plot(r, U, color=cm.INK, lw=1.2)
    ax1.axhline(5.0, color=cm.ORANGE, lw=1.0, ls="--")
    ax1.fill_between(r, 5.0, U, where=(U > 5.0), color=cm.ORANGE_LIGHT, lw=0)
    ax1.text(22, 8.5, r"$E_\alpha$", color=cm.ORANGE, fontsize=8)
    ax1.set_xlim(0, 35)
    ax1.set_ylim(-36, 26)
    ax1.set_xlabel(r"$r$, фм")
    ax1.set_ylabel(r"$U$, МэВ")
    ax1.text(1.0, -25, "ядро", fontsize=8)
    ax1.text(18, 19, "кулоновский\nбарьер", fontsize=8, ha="center")

    # схематическая волновая функция
    r1 = np.linspace(0.4, R, 400)
    r2 = np.linspace(R, 29, 300)
    r3 = np.linspace(29, 35, 300)
    psi1 = 0.8 * np.sin(2.2 * r1)
    psi2 = 0.8 * np.sin(2.2 * R) * np.exp(-(r2 - R) / 3.2)
    psi3 = psi2[-1] * np.cos(1.7 * (r3 - 29))
    ax2.plot(r1, psi1, color=cm.BLUE, lw=1.2)
    ax2.plot(r2, psi2, color=cm.BLUE, lw=1.4)
    ax2.plot(r3, psi3, color=cm.BLUE, lw=1.2)
    ax2.axvspan(R, 29, color=cm.ORANGE_LIGHT, lw=0)
    ax2.set_xlim(0, 35)
    ax2.set_ylim(-1.0, 1.0)
    ax2.set_xlabel(r"$r$, фм")
    ax2.set_ylabel(r"$\psi$")
    ax2.set_yticks([])
    ax2.text(18, 0.72, "подбарьерное\nзатухание", fontsize=8, ha="center")
    ax2.text(0.03, 0.94, "б", transform=ax2.transAxes, fontsize=10, va="top")
    ax1.text(0.03, 0.94, "а", transform=ax1.transAxes, fontsize=10, va="top")
    fig.tight_layout(w_pad=1.5)
    cm.save(fig, "alpha-tunneling")


if __name__ == "__main__":
    nuclear_density()
    hyperfine()
    binding_energy()
    mass_parabola()
    radioactive_decay()
    alpha_tunneling()
