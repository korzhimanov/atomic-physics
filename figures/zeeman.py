"""Глава «Эффект Зеемана»: классический триплет, векторная модель, дублет натрия,
эффект Пашена — Бака и линейный эффект Штарка."""
import os

import numpy as np
from matplotlib.patches import Ellipse

import common as cm

PREVIEW = os.environ.get("ZPREVIEW")


def save(fig, name):
    """Сохраняет SVG для книги и, если задан ZPREVIEW, PNG для просмотра."""
    if PREVIEW:
        fig.savefig(os.path.join(PREVIEW, name + ".png"), dpi=130)
    cm.save(fig, name)


def line(ax, x0, x1, y, color=None, lw=1.3, **kw):
    ax.plot([x0, x1], [y, y], color=color or cm.C_LEVEL, lw=lw,
            solid_capstyle="butt", **kw)


def mlabel(m):
    """Подпись магнитного квантового числа: +1/2, −3/2, +1 и т. п."""
    sign = "+" if m >= 0 else "−"
    a = abs(m)
    if abs(a - round(a)) < 1e-9:
        return sign + f"{int(round(a))}"
    if abs(2 * a - round(2 * a)) < 1e-9:
        return sign + f"{int(round(2 * a))}/2"
    return sign + f"{a:.1f}"


def zeeman_triplet():
    """Разложение колебания на π- и σ-компоненты и спектры при двух направлениях наблюдения."""
    fig, (a1, a2) = cm.subplots(1, 2, width=4.5, height=2.5,
                                gridspec_kw=dict(width_ratios=[1.0, 1.5], wspace=0.1))
    # --- (а) разложение движения электрона
    cm.scheme_axes(a1, (-1.35, 1.35), (-1.15, 1.7))
    cm.arrow(a1, (0.55, -0.55), (0.55, 1.55), color=cm.MUTED, lw=0.9, ms=7)
    a1.text(0.62, 1.48, r"$\vec B$", fontsize=9, va="top")
    t = np.linspace(0, 2 * np.pi, 300)
    cx, cy, rx, ry = 0.55, -0.35, 0.8, 0.24
    a1.add_patch(Ellipse((cx, cy), 2 * rx, 2 * ry, fc=cm.BLUE_LIGHT, ec="none", alpha=0.6, zorder=0))
    a1.plot(cx + rx * np.cos(t), cy + ry * np.sin(t), color=cm.BLUE, lw=1.2)
    for ang in (np.radians(60), np.radians(240)):
        p = np.array([cx + rx * np.cos(ang), cy + ry * np.sin(ang)])
        d = np.array([-rx * np.sin(ang), ry * np.cos(ang)])
        d = d / np.hypot(*d)
        cm.arrow(a1, p - 0.17 * d, p + 0.17 * d, color=cm.BLUE, lw=1.1, ms=6)
    a1.text(cx, cy - 0.5, r"$\sigma^\pm$", fontsize=9, ha="center", va="top", color=cm.BLUE)
    cm.arrow(a1, (-0.85, -0.35), (-0.85, 0.9), color=cm.ORANGE, lw=1.2, ms=6, style="<|-|>")
    a1.text(-0.95, -0.3, r"$\pi$", fontsize=9, ha="right", va="top", color=cm.ORANGE)

    # --- (б) спектр
    a2.axis("off")
    a2.set_xlim(-2.25, 2.3)
    a2.set_ylim(-1.0, 3.6)
    h = 0.72
    # поперёк поля: три линии
    y = 2.2
    for x, lab in [(-1, r"$\sigma^-$"), (0, r"$\pi$"), (1, r"$\sigma^+$")]:
        a2.plot([x, x], [y, y + h], color=cm.INK, lw=1.5, solid_capstyle="butt")
        a2.text(x, y + h + 0.06, lab, ha="center", va="bottom", fontsize=9)
    for x in (-1, 1):
        a2.annotate("", xy=(x - 0.24, y - 0.32), xytext=(x + 0.24, y - 0.32),
                    arrowprops=dict(arrowstyle="<|-|>", color=cm.INK2, lw=0.9, mutation_scale=9))
    a2.annotate("", xy=(0, y - 0.2), xytext=(0, y - 0.44),
                arrowprops=dict(arrowstyle="<|-|>", color=cm.INK2, lw=0.9, mutation_scale=9))
    a2.text(-2.2, 3.55, "поперёк поля", ha="left", va="top", fontsize=7.5, color=cm.INK2)
    # вдоль поля: две линии
    y = 0.15
    for x, cw, lab in [(-1, True, r"$\sigma^-$"), (1, False, r"$\sigma^+$")]:
        a2.plot([x, x], [y, y + h], color=cm.INK, lw=1.5, solid_capstyle="butt")
        a2.text(x, y + h + 0.06, lab, ha="center", va="bottom", fontsize=9)
        cx2, cy2 = x, y - 0.3
        a2.add_patch(Ellipse((cx2, cy2), 0.38, 0.15, fill=False, ec=cm.INK2, lw=0.9))
        ang = np.radians(150 if cw else 330)
        p = np.array([cx2 + 0.19 * np.cos(ang), cy2 + 0.075 * np.sin(ang)])
        d = np.array([-0.19 * np.sin(ang), 0.075 * np.cos(ang)])
        d = d / np.hypot(*d) * (1 if cw else -1)
        cm.arrow(a2, p - 0.1 * d, p + 0.1 * d, color=cm.INK2, lw=0.8, ms=5)
    a2.text(-2.2, 1.5, "вдоль поля", ha="left", va="top", fontsize=7.5, color=cm.INK2)
    # ось частот
    cm.arrow(a2, (-2.05, -0.62), (2.1, -0.62), color=cm.INK2, lw=0.7, ms=7)
    for x, lab in [(-1, r"$\nu_0-\nu_L$"), (0, r"$\nu_0$"), (1, r"$\nu_0+\nu_L$")]:
        a2.plot([x, x], [-0.62, -0.56], color=cm.INK2, lw=0.6)
        a2.text(x, -0.67, lab, ha="center", va="top", fontsize=7.5)
    save(fig, "zeeman-triplet")


def zeeman_vector():
    """Векторная модель: μ не параллелен J, в энергию входит проекция μ на J.

    Диаграмма развёрнута: поле (и вектор J) направлены вправо, чтобы рисунок
    оставался компактным. Состояние ²P(3/2): L = 1, S = 1/2, J = 3/2."""
    fig, ax = cm.subplots(width=3.9, height=1.9)
    cm.scheme_axes(ax, (-4.2, 2.95), (-1.55, 1.95))
    vJ = np.array([2.4, 0.0])
    vL = np.array([1.601, 0.713])
    vS = vJ - vL
    # конусы прецессии L и S вокруг J: обе перпендикулярные составляющие равны
    r = abs(vL[1])
    ax.add_patch(Ellipse((vL[0], 0), 0.16, 2 * r, fill=False, ec=cm.BLUE, lw=0.5, ls=(0, (3, 2))))
    ax.add_patch(Ellipse((vS[0], 0), 0.16, 2 * r, fill=False, ec=cm.ORANGE, lw=0.5, ls=(0, (3, 2))))
    # механические моменты
    cm.arrow(ax, (0, 0), vJ, color=cm.INK, lw=1.4, ms=7)
    cm.arrow(ax, (0, 0), vL, color=cm.BLUE, lw=1.2, ms=6)
    cm.arrow(ax, (0, 0), vS, color=cm.ORANGE, lw=1.2, ms=6)
    # магнитные моменты: μ_L = −L, μ_S = −2S
    muL = -vL
    muS = -2.0 * vS
    mu = muL + muS
    cm.arrow(ax, (0, 0), muL, color=cm.BLUE, lw=1.0, ms=5, ls=(0, (4, 2)))
    cm.arrow(ax, (0, 0), muS, color=cm.ORANGE, lw=1.0, ms=5, ls=(0, (4, 2)))
    cm.arrow(ax, (0, 0), mu, color=cm.VIOLET, lw=1.5, ms=7)
    # достроенный параллелограмм
    ax.plot([muS[0], mu[0]], [muS[1], mu[1]], color=cm.MUTED, lw=0.6, ls=(0, (2, 2)))
    ax.plot([muL[0], mu[0]], [muL[1], mu[1]], color=cm.MUTED, lw=0.6, ls=(0, (2, 2)))
    # проекция μ на J
    proj = np.dot(mu, vJ) / np.dot(vJ, vJ) * vJ
    ax.plot([mu[0], proj[0]], [mu[1], proj[1]], color=cm.MUTED, lw=0.6, ls=":")
    ax.plot([0, proj[0]], [0, proj[1]], color=cm.VIOLET, lw=1.5)
    ax.plot(proj[0], proj[1], "o", color=cm.VIOLET, ms=3.5)
    # подписи
    ax.text(vJ[0] + 0.1, 0.12, r"$\vec J$", fontsize=10, ha="left")
    ax.text(vL[0] + 0.02, vL[1] + 0.14, r"$\vec L$", fontsize=10, ha="center")
    ax.text(vS[0] + 0.05, vS[1] - 0.12, r"$\vec S$", fontsize=10, ha="left", va="top")
    ax.text(muL[0] - 0.04, muL[1] - 0.14, r"$\vec\mu_L$", fontsize=9, ha="right", va="top", color=cm.BLUE)
    ax.text(muS[0] - 0.02, muS[1] + 0.1, r"$\vec\mu_S$", fontsize=9, ha="center", va="bottom", color=cm.ORANGE)
    ax.text(mu[0] - 0.1, mu[1] + 0.1, r"$\vec\mu$", fontsize=10, ha="center", va="bottom", color=cm.VIOLET)
    ax.text(proj[0] - 0.08, -0.16, r"$\mu_J$", fontsize=8.5, ha="right", va="top", color=cm.VIOLET)
    save(fig, "zeeman-vector")


def zeeman_na():
    """Дублет натрия: схема подуровней и спектры D1 и D2."""
    fig, (a1, a2) = cm.subplots(1, 2, width=4.7, height=3.2,
                                gridspec_kw=dict(width_ratios=[1.0, 1.1], wspace=0.06))
    terms = [
        (r"$^2P_{3/2}$", 4 / 3, 1.5, 4.4, 5.18, r"$g=4/3$"),
        (r"$^2P_{1/2}$", 2 / 3, 0.5, 3.0, 3.2, r"$g=2/3$"),
        (r"$^2S_{1/2}$", 2.0, 0.5, 0.6, 1.02, r"$g=2$"),
    ]
    scale = 0.34
    sub = {}
    for name, g, J, y0, ylab, glab in terms:
        vals, m = [], -J
        while m <= J + 1e-9:
            vals.append((m, y0 + scale * g * m))
            m += 1
        sub[name] = vals
    # --- схема уровней
    a1.axis("off")
    a1.set_xlim(-0.95, 3.3)
    a1.set_ylim(-0.35, 5.8)
    for name, g, J, y0, ylab, glab in terms:
        if name != r"$^2S_{1/2}$":
            for m, y in sub[name]:
                line(a1, 0.0, 0.9, y, lw=1.4)
        xlab = 2.15 if name == r"$^2S_{1/2}$" else 0.45
        a1.text(xlab, ylab, name, ha="center", va="bottom", fontsize=8.5)
    # подписи m: у ²P(1/2) уровни слишком близки, подписываем пару целиком
    for m, y in sub[r"$^2P_{3/2}$"]:
        a1.text(-0.08, y, f"${mlabel(m)}$", ha="right", va="center", fontsize=7)
    a1.text(-0.08, 3.0, r"$\pm1/2$", ha="right", va="center", fontsize=7)
    for m, y in sub[r"$^2S_{1/2}$"]:
        a1.text(2.72, y, f"${mlabel(m)}$", ha="left", va="center", fontsize=7)
    # нижний терм
    for m, y in sub[r"$^2S_{1/2}$"]:
        line(a1, 1.7, 2.6, y, lw=1.4)
    # переходы
    for name, col in [(r"$^2P_{1/2}$", cm.BLUE), (r"$^2P_{3/2}$", cm.ORANGE)]:
        for mu, yu in sub[name]:
            for ml, yl in sub[r"$^2S_{1/2}$"]:
                if abs(mu - ml) <= 1.0 + 1e-9:
                    a1.plot([0.9, 1.7], [yu, yl], color=col, lw=0.65, alpha=0.95)
    # легенда
    a1.plot([2.7, 3.1], [5.35, 5.35], color=cm.BLUE, lw=1.2)
    a1.text(2.67, 5.35, r"$D_1$", ha="right", va="center", fontsize=8.5, color=cm.BLUE)
    a1.plot([2.7, 3.1], [5.0, 5.0], color=cm.ORANGE, lw=1.2)
    a1.text(2.67, 5.0, r"$D_2$", ha="right", va="center", fontsize=8.5, color=cm.ORANGE)
    # --- спектр
    a2.axis("off")
    a2.set_xlim(-2.3, 2.4)
    a2.set_ylim(-1.0, 3.2)
    h = 0.85
    spec = [
        ("D_2", cm.ORANGE, 1.95, [(-5 / 3, 1 / 3), (-1, 1.0), (-1 / 3, 2 / 3),
                                  (1 / 3, 2 / 3), (1, 1.0), (5 / 3, 1 / 3)]),
        ("D_1", cm.BLUE, 0.45, [(-4 / 3, 1.0), (-2 / 3, 0.5), (2 / 3, 0.5), (4 / 3, 1.0)]),
    ]
    for name, col, yb, comps in spec:
        for x, I in comps:
            a2.plot([x, x], [yb, yb + h * I], color=col, lw=1.5, solid_capstyle="butt")
        a2.plot([-2.0, 2.0], [yb, yb], color=cm.MUTED, lw=0.5)
        a2.text(-2.25, yb + h + 0.05, f"${name}$", color=col, fontsize=9, ha="left", va="bottom")
    cm.arrow(a2, (-2.0, -0.6), (2.05, -0.6), color=cm.INK2, lw=0.7, ms=7)
    for x in (-2, -1, 0, 1, 2):
        a2.plot([x, x], [-0.6, -0.54], color=cm.INK2, lw=0.6)
        a2.text(x, -0.66, f"{x:d}".replace("-", "−"), ha="center", va="top", fontsize=7.5)
    a2.text(2.12, -0.66, r"$\mu_BB/h$", ha="left", va="top", fontsize=8)
    save(fig, "zeeman-na")


def _paschen_back_levels():
    """Уровни терма ²P натрия в магнитном поле: диагонализация блоков по m_J.

    Возвращает x = μ_BH/Δ и энергии в единицах Δ."""
    u = np.array([np.sqrt(2 / 3), np.sqrt(1 / 3)])   # |3/2, m> через |m_L, m_S>
    x = np.linspace(0, 3, 400)
    out = []
    for slopes in ([2.0], [-2.0], [0.0, 1.0], [0.0, -1.0]):
        if len(slopes) == 1:
            out.append(1 + x * slopes[0])
            continue
        Hso = np.outer(u, u)
        E = np.array([np.linalg.eigvalsh(Hso + xx * np.diag(slopes)) for xx in x])
        out.extend([E[:, 0], E[:, 1]])
    return x, out


def zeeman_paschen_bach():
    """Энергии подуровней ²P в магнитном поле: переход от сложного эффекта к триплету."""
    fig, ax = cm.subplots(width=3.9, height=3.0)
    x, curves = _paschen_back_levels()
    for c in curves:
        ax.plot(x, c, color=cm.ORANGE, lw=1.0)
    ax.axvline(1, color=cm.MUTED, lw=0.8, ls=(0, (4, 3)))
    ax.set_xlim(0, 3)
    ax.set_ylim(-6.5, 7.5)
    ax.set_xlabel(r"$\mu_BB/\Delta$")
    ax.set_ylabel(r"$E/\Delta$")
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", "1"])
    ax.set_xticks([0, 1, 2, 3])
    top = ax.secondary_xaxis("top", functions=(lambda v: v * 36.8, lambda h: h / 36.8))
    top.set_xlabel("$B$, Тл", fontsize=8)
    top.tick_params(labelsize=7.5)
    ax.text(0.95, 7.2, r"$\mu_BB = \Delta$", fontsize=7.5, ha="right", va="top")
    ax.text(0.1, 1.13, r"$^{2}P_{3/2}$", fontsize=8, color=cm.INK2, ha="left", va="bottom")
    ax.text(0.1, -0.08, r"$^{2}P_{1/2}$", fontsize=8, color=cm.INK2, ha="left", va="top")
    # асимптотические наклоны
    for y, lab in [(7, "2"), (4, "1"), (0, "0"), (-2, "−1")]:
        ax.text(3.03, y, rf"${lab}$", fontsize=8, color=cm.INK2, va="center")
    ax.text(1.8, 7.3, r"$m_L+2m_S$", fontsize=7.5, color=cm.INK2, ha="right", va="top")
    save(fig, "zeeman-paschen-bach")


def stark_hydrogen():
    """Линейный эффект Штарка для n = 2 водорода и квадратичный для основного состояния."""
    fig, (a1, a2) = cm.subplots(1, 2, width=4.4, height=2.6,
                                gridspec_kw=dict(width_ratios=[1.25, 1.0], wspace=0.42))
    ea0 = 1.602176634e-19 * 5.29177210903e-11      # Кл·м
    Ev = 1.602176634e-19
    eps0 = 8.8541878128e-12
    E = np.linspace(0, 10, 200)
    field = E * 1e7                                # В/м; 10 единиц = 10^5 В/см
    shift = 3 * ea0 * field / Ev * 1e3             # мэВ
    a1.plot(E, shift, color=cm.BLUE, lw=1.2)
    a1.plot(E, -shift, color=cm.BLUE, lw=1.2)
    a1.plot(E, np.zeros_like(E), color=cm.ORANGE, lw=1.2)
    a1.set_xlim(0, 10.4)
    a1.set_ylim(-19, 19)
    a1.set_xlabel(r"$\mathcal{E}$, $10^5$ В/см")
    a1.set_ylabel("сдвиг, мэВ")
    a1.set_yticks([-15, 0, 15])
    a1.text(6.2, 14.0, r"$+3ea_0\mathcal{E}$", ha="right", va="bottom", fontsize=7.5)
    a1.text(6.2, -14.0, r"$-3ea_0\mathcal{E}$", ha="right", va="top", fontsize=7.5)
    a1.text(4.0, 0.9, r"$|m|=1$", ha="left", va="bottom", fontsize=7.5, color=cm.ORANGE)
    a1.set_title("$n=2$: линейный", fontsize=8.5)
    # квадратичный эффект: α = 4πϵ₀ · 4,5 a₀³
    alpha = 4 * np.pi * eps0 * 4.5 * (5.29177210903e-11) ** 3
    q = 0.5 * alpha * field ** 2 / Ev * 1e6        # мкэВ
    a2.plot(E, -q, color=cm.VIOLET, lw=1.3)
    a2.set_xlim(0, 10.4)
    a2.set_ylim(-2.9, 0.55)
    a2.set_xlabel(r"$\mathcal{E}$, $10^5$ В/см")
    a2.set_ylabel("сдвиг, мкэВ")
    a2.set_yticks([-2, -1, 0])
    a2.set_title("$1s$: квадратичный", fontsize=8.5)
    a2.text(7.4, -2.45, r"$-\frac{1}{2}\alpha\mathcal{E}^2$", ha="right", va="top", fontsize=8)
    save(fig, "stark-hydrogen")


if __name__ == "__main__":
    zeeman_triplet()
    zeeman_vector()
    zeeman_na()
    zeeman_paschen_bach()
    stark_hydrogen()
