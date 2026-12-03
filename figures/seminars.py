"""Рисунки к семинарам."""
import numpy as np

import common as cm


def infinite_well():
    """Семинар 4: уровни и волновые функции в бесконечно глубокой яме."""
    fig, ax = cm.subplots(width=2.6, height=2.5)
    a = 1.0
    x = np.linspace(0, a, 400)
    for n in (1, 2, 3):
        En = n**2
        psi = np.sin(np.pi * n * x / a)
        ax.plot([0, a], [En, En], color=cm.C_LEVEL, lw=1.0)
        ax.plot(x, En + 0.8 * psi, color=cm.C_PSI, lw=1.1)
        ax.text(a + 0.06, En, f"$E_{n}$", va="center", fontsize=8)
    ax.plot([0, 0], [0, 11], color=cm.C_POT, lw=1.6)
    ax.plot([a, a], [0, 11], color=cm.C_POT, lw=1.6)
    ax.plot([0, a], [0, 0], color=cm.C_POT, lw=1.0)
    ax.text(0, -0.3, "$0$", ha="center", va="top", fontsize=8)
    ax.text(a, -0.3, "$a$", ha="center", va="top", fontsize=8)
    ax.text(-0.06, 10.4, r"$U = \infty$", ha="right", va="center", fontsize=8)
    ax.text(a + 0.06, 10.4, r"$U = \infty$", ha="left", va="center", fontsize=8)
    ax.set_xlim(-0.45, 1.45)
    ax.set_ylim(-1.2, 11.2)
    ax.axis("off")
    cm.save(fig, "infinite-well")


def spherical_well():
    """Семинар 4: графическое решение уравнения для сферической прямоугольной ямы.

    В переменных ξ = ka, η = κa условие сшивки имеет вид η = −ξ ctg ξ, а
    ξ² + η² = ρ², где ρ = √(2mU₀)a/ħ. Уровни — точки пересечения кривых."""
    fig, ax = cm.subplots(width=3.4, height=2.5)
    for k in range(3):
        xi = np.linspace((k + 0.5) * np.pi + 1e-3, (k + 1) * np.pi - 0.03, 400)
        ax.plot(xi, -xi / np.tan(xi), color=cm.BLUE, lw=1.3)
    t = np.linspace(0, np.pi / 2, 200)
    for rho, col in [(1.2, cm.MUTED), (4.0, cm.ORANGE), (7.0, cm.ORANGE)]:
        ax.plot(rho * np.cos(t), rho * np.sin(t), color=col, lw=0.9, ls=(0, (4, 2)))
        ax.text(rho * np.cos(np.radians(78)) + 0.1, rho * np.sin(np.radians(78)),
                f"$\\rho = {rho:g}$".replace(".", "{,}"), fontsize=7.5, va="bottom")
        # точки пересечения
        for k in range(3):
            lo, hi = (k + 0.5) * np.pi + 1e-6, min((k + 1) * np.pi - 1e-6, rho)
            if lo >= hi:
                continue
            f = lambda x: x**2 * (1 + 1 / np.tan(x) ** 2) - rho**2
            from scipy.optimize import brentq
            try:
                xs = brentq(f, lo, hi - 1e-9)
            except ValueError:
                continue
            ax.plot(xs, -xs / np.tan(xs), "o", ms=3.5, color=cm.INK, zorder=4)
    for k in range(1, 4):
        ax.axvline(k * np.pi - np.pi / 2, color=cm.GRID, lw=0.6, zorder=0)
    ax.set_xticks([np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi, 5 * np.pi / 2, 3 * np.pi])
    ax.set_xticklabels([r"$\frac{\pi}{2}$", r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$",
                        r"$\frac{5\pi}{2}$", r"$3\pi$"])
    ax.set_xlim(0, 9.6)
    ax.set_ylim(0, 7.6)
    ax.set_xlabel(r"$\xi = ka$")
    ax.set_ylabel(r"$\eta = \kappa a$")
    ax.text(5.3, 0.3, r"$\eta = -\xi\,\mathrm{ctg}\,\xi$", fontsize=8, color=cm.INK)
    cm.save(fig, "spherical-well-solution")


def hydrogen_1s_density():
    """Семинар 5: радиальная плотность вероятности состояния 1s."""
    fig, ax = cm.subplots(width=3.3, height=2.3)
    x = np.linspace(0, 4.6, 600)
    rho = 4 * x**2 * np.exp(-2 * x)
    ax.fill_between(x, 0, rho, color=cm.BLUE_LIGHT, alpha=0.5, lw=0)
    ax.plot(x, rho, color=cm.C_PSI, lw=1.4)
    ax.axvline(1.0, color=cm.ORANGE, lw=0.9, ls=(0, (4, 2)))
    ax.axvline(1.5, color=cm.VIOLET, lw=0.9, ls=(0, (4, 2)))
    ax.plot([1.0], [4 / np.e**2], "o", color=cm.ORANGE, ms=4)
    ax.text(0.96, 0.615, r"$r_{\max} = r_B$", ha="right", va="bottom",
            fontsize=8, color=cm.ORANGE)
    ax.text(1.66, 0.30, r"$\langle r\rangle = \frac{3}{2}r_B$", fontsize=8,
            color=cm.VIOLET, va="bottom")
    ax.text(4.45, 0.30, r"$\rho \propto r^2e^{-2r/r_B}$", ha="right", va="bottom",
            fontsize=8, color=cm.INK2)
    ax.set_xlim(0, 4.6)
    ax.set_ylim(0, 0.66)
    ax.set_xticks([0, 1, 2, 3, 4])
    ax.set_yticks([0, 0.2, 0.4])
    ax.set_xlabel(r"$r/r_B$")
    ax.set_ylabel(r"$\rho(r)\,r_B$")
    cm.save(fig, "hydrogen-1s-density")


def level_diagram(ax, x0, x1, y, label=None, side="right", color=None, lw=1.4):
    """Горизонтальный уровень с подписью справа или слева."""
    ax.plot([x0, x1], [y, y], color=color or cm.C_LEVEL, lw=lw)
    if label:
        if side == "right":
            ax.text(x1 + 0.08, y, label, va="center", fontsize=8.5)
        else:
            ax.text(x0 - 0.08, y, label, va="center", ha="right", fontsize=8.5)


def ly_alpha_doublet():
    """Семинар 6: тонкая структура линии лайман-альфа."""
    fig, ax = cm.subplots(width=3.6, height=2.4)
    ax.axis("off")
    ax.set_xlim(-0.4, 4.9)
    ax.set_ylim(-0.8, 2.7)
    level_diagram(ax, 0.2, 3.6, 0.0, r"$1s_{1/2}$")
    level_diagram(ax, 0.9, 2.8, 1.45, r"$2s_{1/2},\ 2p_{1/2}$")
    level_diagram(ax, 0.9, 2.8, 2.15, r"$2p_{3/2}$")
    # разрешённые переходы
    cm.arrow(ax, (1.35, 2.15), (1.35, 0.0), color=cm.C_PHOTON, lw=1.0, ms=7)
    cm.arrow(ax, (1.85, 1.45), (1.85, 0.0), color=cm.C_PHOTON, lw=1.0, ms=7)
    ax.text(1.44, 1.02, r"$\tilde\nu_2$", fontsize=8.5, color=cm.C_PHOTON, va="center")
    ax.text(1.94, 0.70, r"$\tilde\nu_1$", fontsize=8.5, color=cm.C_PHOTON, va="center")
    # запрещённый переход
    ax.plot([2.5, 2.5], [1.45, 0.0], color=cm.MUTED, lw=0.8, ls=(0, (3, 2)))
    ax.plot([2.44, 2.56], [0.79, 0.65], color=cm.MUTED, lw=0.8)
    ax.plot([2.44, 2.56], [0.65, 0.79], color=cm.MUTED, lw=0.8)
    ax.text(2.62, 0.72, "запрещён", fontsize=7.5, color=cm.INK2, va="center")
    # величина расщепления
    cm.arrow(ax, (0.72, 1.45), (0.72, 2.15), color=cm.INK, lw=0.7, ms=5, style="<|-|>")
    ax.text(0.64, 1.80, r"$\alpha^2R_H/16$", ha="right", va="center", fontsize=8)
    cm.save(fig, "ly-alpha-doublet")


def zeeman_d1_p1():
    """Семинар 6: шесть компонент зеемановского расщепления ³D₁ → ³P₁."""
    fig, ax = cm.subplots(width=3.8, height=2.2)
    shifts = [-1.5, -1, -0.5, 0.5, 1, 1.5]
    labels = [r"$\sigma^-$", r"$\pi$", r"$\sigma^-$",
              r"$\sigma^+$", r"$\pi$", r"$\sigma^+$"]
    colors = [cm.BLUE, cm.ORANGE, cm.BLUE, cm.BLUE, cm.ORANGE, cm.BLUE]
    for x, lab, col in zip(shifts, labels, colors):
        ax.plot([x, x], [0, 1], color=col, lw=1.7, solid_capstyle="butt")
        ax.text(x, 1.07, lab, ha="center", va="bottom", fontsize=8.5, color=col)
    # в центре — промежуток ω_L, на краю — расстояние ω_L/2
    ax.annotate("", xy=(-0.5, 1.33), xytext=(0.5, 1.33),
                arrowprops=dict(arrowstyle="<|-|>", color=cm.INK2, lw=0.8,
                                mutation_scale=6))
    ax.text(0.0, 1.38, r"$\omega_L$", ha="center", va="bottom", fontsize=8)
    ax.annotate("", xy=(1.0, 1.33), xytext=(1.5, 1.33),
                arrowprops=dict(arrowstyle="<|-|>", color=cm.INK2, lw=0.8,
                                mutation_scale=6))
    ax.text(1.25, 1.38, r"$\omega_L/2$", ha="center", va="bottom", fontsize=8)
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-0.25, 1.62)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks(shifts)
    ax.set_xticklabels([r"$-\frac{3}{2}$", r"$-1$", r"$-\frac{1}{2}$",
                        r"$\frac{1}{2}$", r"$1$", r"$\frac{3}{2}$"])
    ax.set_xlabel(r"сдвиг частоты, $\omega_L$")
    cm.save(fig, "zeeman-d1-p1")


if __name__ == "__main__":
    infinite_well()
    spherical_well()
    hydrogen_1s_density()
    ly_alpha_doublet()
    zeeman_d1_p1()
