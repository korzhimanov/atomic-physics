"""Глава 16: рисунки к физике элементарных частиц."""
import numpy as np
from matplotlib.patches import Rectangle

import common as cm


def wavy(ax, p0, p1, n=13, amp=0.035, color=cm.C_PHOTON, lw=1.1):
    t = np.linspace(0, 1, 600)
    x = p0[0] + (p1[0] - p0[0]) * t
    y = p0[1] + (p1[1] - p0[1]) * t
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = np.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    x = x + amp * np.sin(2 * np.pi * n * t) * nx
    y = y + amp * np.sin(2 * np.pi * n * t) * ny
    ax.plot(x, y, color=color, lw=lw)


def fermion(ax, p0, p1, direction=1, color=cm.INK, lw=1.2, label=None,
            at_start=False):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=lw)
    t = 0.55
    x = p0[0] + (p1[0] - p0[0]) * t
    y = p0[1] + (p1[1] - p0[1]) * t
    dx = direction * (p1[0] - p0[0])
    dy = direction * (p1[1] - p0[1])
    ax.annotate("", xy=(x + 0.001 * dx, y + 0.001 * dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=0.8,
                                mutation_scale=8))
    if label:
        tt = 0.14 if at_start else 0.86
        xx = p0[0] + (p1[0] - p0[0]) * tt
        yy = p0[1] + (p1[1] - p0[1]) * tt
        ax.text(xx, yy + 0.07, label, fontsize=7, va="bottom", ha="center")


def feynman_diagrams():
    fig, axes = cm.subplots(2, 2, width=0.9 * cm.TEXTWIDTH, height=3.1)
    for ax in axes.ravel():
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-0.75, 0.75)
        ax.set_aspect("equal")
        ax.axis("off")

    ax = axes[0, 0]
    fermion(ax, (-1.1, 0.45), (-0.1, 0.15), label=r"$e^-$", at_start=True)
    fermion(ax, (-0.1, 0.15), (1.1, 0.45), label=r"$e^-$")
    fermion(ax, (-1.1, -0.45), (-0.1, -0.15), label=r"$e^-$", at_start=True)
    fermion(ax, (-0.1, -0.15), (1.1, -0.45), label=r"$e^-$")
    wavy(ax, (-0.1, 0.15), (-0.1, -0.15))
    ax.text(-1.2, 0.68, "а", fontsize=10, va="top")

    ax = axes[0, 1]
    fermion(ax, (-1.1, 0.35), (0, 0), label=r"$e^-$", at_start=True)
    fermion(ax, (-1.1, -0.35), (0, 0), direction=-1, label=r"$e^+$",
            at_start=True)
    wavy(ax, (0, 0), (1.1, 0.35))
    wavy(ax, (0, 0), (1.1, -0.35))
    ax.text(1.12, 0.40, r"$\gamma$", fontsize=7, va="bottom")
    ax.text(1.12, -0.40, r"$\gamma$", fontsize=7, va="top")
    ax.text(-1.2, 0.68, "б", fontsize=10, va="top")

    ax = axes[1, 0]
    fermion(ax, (-1.1, 0.30), (0, 0), label=r"$e^-$", at_start=True)
    wavy(ax, (-1.1, -0.30), (0, 0))
    fermion(ax, (0, 0), (1.1, 0.30), label=r"$e^-$")
    wavy(ax, (0, 0), (1.1, -0.30))
    ax.text(-1.15, -0.40, r"$\gamma$", fontsize=7, va="top")
    ax.text(1.12, -0.35, r"$\gamma$", fontsize=7, va="top")
    ax.text(-1.2, 0.68, "в", fontsize=10, va="top")

    ax = axes[1, 1]
    wavy(ax, (-1.1, 0), (0, 0))
    fermion(ax, (0, 0), (1.1, 0.35), label=r"$e^-$")
    fermion(ax, (0, 0), (1.1, -0.35), direction=-1, label=r"$e^+$")
    ax.text(-1.15, 0.05, r"$\gamma$", fontsize=7, va="bottom")
    ax.text(-1.2, 0.68, "г", fontsize=10, va="top")

    fig.tight_layout(w_pad=0.6, h_pad=0.4)
    cm.save(fig, "feynman-diagrams")


def isospin_multiplets():
    fig, ax = cm.subplots(width=0.62 * cm.TEXTWIDTH, height=2.4)
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-0.15, 1.12)
    ax.axis("off")

    cm.axis_arrows(ax, xlabel=r"$T_3$", ylim=(0, 1.05))
    ax.plot([-0.5, 0.5], [0.78, 0.78], color=cm.MUTED, ls=":", lw=0.7)
    ax.plot([-1.0, 1.0], [0.30, 0.30], color=cm.MUTED, ls=":", lw=0.7)

    for x, txt, mass in ((0.5, r"$p$", "938,3"), (-0.5, r"$n$", "939,6")):
        ax.plot(x, 0.78, "o", ms=20, mfc=cm.BLUE_LIGHT, mec=cm.BLUE, mew=1.0)
        ax.text(x, 0.78, txt, ha="center", va="center", fontsize=9)
        ax.text(x, 0.67, mass, ha="center", va="top", fontsize=7, color=cm.INK2)
    ax.text(-1.35, 0.86, r"$T=1/2$", fontsize=8)

    for x, txt in ((-1.0, r"$\pi^-$"), (0.0, r"$\pi^0$"), (1.0, r"$\pi^+$")):
        ax.plot(x, 0.30, "o", ms=20, mfc=cm.ORANGE_LIGHT, mec=cm.ORANGE, mew=1.0)
        ax.text(x, 0.30, txt, ha="center", va="center", fontsize=9)
    ax.text(-1.35, 0.38, r"$T=1$", fontsize=8)
    ax.text(0, 0.12, "нуклоны и пионы", ha="center", fontsize=8, color=cm.INK2)
    fig.tight_layout()
    cm.save(fig, "isospin-multiplets")


def neutrino_oscillation():
    fig, ax = cm.subplots(width=0.8 * cm.TEXTWIDTH, height=2.6)
    x = np.linspace(0, 100, 700)
    dm2 = 7.5e-5
    theta = np.deg2rad(33.5)
    phase = 1.27 * dm2 * 1000 * x
    p = 1 - np.sin(2 * theta) ** 2 * np.sin(phase) ** 2
    ax.plot(x, p, color=cm.BLUE, lw=1.4)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel(r"$L/E$, км/МэВ")
    ax.set_ylabel(r"$P(\nu_e\to\nu_e)$")
    ax.set_yticks([0, 0.5, 1])
    ax.axhline(1 - np.sin(2 * theta) ** 2, color=cm.MUTED, ls=":", lw=0.7)
    fig.tight_layout()
    cm.save(fig, "neutrino-oscillation")


def quark_confinement():
    fig, axes = cm.subplots(1, 3, width=0.9 * cm.TEXTWIDTH, height=2.2)
    for ax in axes:
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    def quark(ax, x, y, label, color):
        ax.plot(x, y, "o", ms=14, mfc=color, mec=cm.INK, mew=0.7)
        ax.text(x, y, label, ha="center", va="center", fontsize=8)

    def tube(ax, x0, x1, y, width=0.07, color=cm.ORANGE_LIGHT):
        ax.add_patch(Rectangle((x0, y - width / 2), x1 - x0, width,
                               facecolor=color, edgecolor=cm.ORANGE, lw=0.6))

    quark(axes[0], 0.32, 0.5, r"$q$", cm.BLUE_LIGHT)
    quark(axes[0], 0.68, 0.5, r"$\bar q$", cm.ORANGE_LIGHT)
    tube(axes[0], 0.36, 0.64, 0.5)
    axes[0].text(0.5, 0.15, "адрон", ha="center", fontsize=8)

    quark(axes[1], 0.12, 0.5, r"$q$", cm.BLUE_LIGHT)
    quark(axes[1], 0.88, 0.5, r"$\bar q$", cm.ORANGE_LIGHT)
    tube(axes[1], 0.16, 0.84, 0.5, width=0.09)
    axes[1].annotate("", xy=(0.5, 0.75), xytext=(0.5, 0.35),
                     arrowprops=dict(arrowstyle="<->", color=cm.INK2, lw=0.7))
    axes[1].text(0.5, 0.83, "растяжение", ha="center", fontsize=8)

    quark(axes[2], 0.18, 0.5, r"$q$", cm.BLUE_LIGHT)
    quark(axes[2], 0.38, 0.5, r"$\bar q'$", cm.ORANGE_LIGHT)
    quark(axes[2], 0.62, 0.5, r"$q'$", cm.BLUE_LIGHT)
    quark(axes[2], 0.82, 0.5, r"$\bar q$", cm.ORANGE_LIGHT)
    tube(axes[2], 0.22, 0.34, 0.5, width=0.05)
    tube(axes[2], 0.66, 0.78, 0.5, width=0.05)
    axes[2].text(0.5, 0.82, "рождение пары", ha="center", fontsize=8)
    axes[2].text(0.5, 0.16, "два адрона", ha="center", fontsize=8)

    for ax, label in zip(axes, ("а", "б", "в")):
        ax.text(0.02, 0.04, label, fontsize=10, va="bottom")
    fig.tight_layout(w_pad=0.6)
    cm.save(fig, "quark-confinement")


def standard_model():
    fig, ax = cm.subplots(width=0.95 * cm.TEXTWIDTH, height=3.3)
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0.4, 7.75)
    ax.axis("off")

    def box(x, y, w, h, title, mass, face, edge):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=face, edgecolor=edge, lw=0.8))
        ax.text(x + w / 2, y + h * 0.63, title, ha="center", va="center", fontsize=8)
        ax.text(x + w / 2, y + h * 0.25, mass, ha="center", va="center",
                fontsize=6, color=cm.INK2)

    xs = [0.2, 2.35, 4.5]
    w, h = 1.85, 0.78
    for x, gen in zip(xs, ("I", "II", "III")):
        ax.text(x + w / 2, 7.15, gen, ha="center", va="center", fontsize=10)

    quarks = [
        [(r"$u$", "2,2 МэВ"), (r"$c$", "1,27 ГэВ"), (r"$t$", "173 ГэВ")],
        [(r"$d$", "4,7 МэВ"), (r"$s$", "95 МэВ"), (r"$b$", "4,18 ГэВ")],
    ]
    for row, y in zip(quarks, (5.9, 4.95)):
        for x, (name, mass) in zip(xs, row):
            box(x, y, w, h, name, mass, cm.BLUE_LIGHT, cm.BLUE)

    leptons = [
        [(r"$e$", "0,511 МэВ"), (r"$\mu$", "105,7 МэВ"), (r"$\tau$", "1777 МэВ")],
        [(r"$\nu_e$", "<0,45 эВ"), (r"$\nu_\mu$", "<0,45 эВ"), (r"$\nu_\tau$", "<0,45 эВ")],
    ]
    for row, y in zip(leptons, (3.65, 2.70)):
        for x, (name, mass) in zip(xs, row):
            box(x, y, w, h, name, mass, cm.ORANGE_LIGHT, cm.ORANGE)

    bosons = [
        (r"$\gamma$", "0"),
        (r"$g$", "0"),
        (r"$W^\pm$", "80,4 ГэВ"),
        (r"$Z^0$", "91,2 ГэВ"),
        (r"$H$", "125 ГэВ"),
    ]
    for i, (name, mass) in enumerate(bosons):
        y = 6.0 - i * 0.95
        face = "#e6e2fb" if name == r"$H$" else "#d9f0e8"
        edge = cm.VIOLET if name == r"$H$" else cm.AQUA
        box(7.0, y, 1.9, 0.78, name, mass, face, edge)

    ax.text(0.2, 7.55, "фермионы", fontsize=9, color=cm.INK2)
    ax.text(7.0, 7.55, "бозоны", fontsize=9, color=cm.INK2)
    fig.tight_layout()
    cm.save(fig, "standard-model")


def parity_wu():
    fig, ax = cm.subplots(width=0.48 * cm.TEXTWIDTH, height=1.9)
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.axis("off")

    ax.add_patch(Rectangle((-0.13, -0.13), 0.26, 0.26,
                           facecolor=cm.BLUE_LIGHT, edgecolor=cm.BLUE, lw=0.8))
    ax.text(0, 0, r"$^{60}$Co", ha="center", va="center", fontsize=7)
    ax.annotate("", xy=(0, 0.95), xytext=(0, 0.18),
                arrowprops=dict(arrowstyle="-|>", color=cm.INK, lw=1.0))
    ax.text(0.15, 0.98, "спин", fontsize=8, va="center")

    for angle, length in ((-55, 0.78), (-90, 0.95), (-125, 0.78),
                          (55, 0.32), (125, 0.32)):
        a = np.deg2rad(angle)
        x0, y0 = 0.18 * np.cos(a), 0.18 * np.sin(a)
        x1, y1 = length * np.cos(a), length * np.sin(a)
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", color=cm.ORANGE, lw=1.0))
    ax.text(0, -1.05, "электроны", ha="center", fontsize=8, color=cm.INK2)
    fig.tight_layout()
    cm.save(fig, "parity-wu")


if __name__ == "__main__":
    feynman_diagrams()
    isospin_multiplets()
    neutrino_oscillation()
    quark_confinement()
    standard_model()
    parity_wu()
