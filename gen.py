#!/usr/bin/env python3
"""Genera insignias hexagonales SVG para proyectos de 42.

Estilo: hexágono con borde degradado rosa -> azul, interior oscuro,
icono propio por proyecto, cinta con el nombre y estrella dorada
en la versión con bonus.

Uso:  python3 gen.py [directorio_salida]
"""
import math
import os
import sys

PINK = "#ff4fa3"
BLUE = "#4f8dff"
CX, CY, R_OUT, R_IN = 100, 108, 96, 82
FONT = "Verdana, DejaVu Sans, sans-serif"
MONO = "DejaVu Sans Mono, Menlo, Consolas, monospace"

# Atajos de estilo para los iconos
W = 'stroke="#fff" fill="none" stroke-linecap="round" stroke-linejoin="round"'
G = 'stroke="url(#g)" fill="none" stroke-linecap="round" stroke-linejoin="round"'


def hexagon(r, cx=CX, cy=CY):
    pts = []
    for i in range(6):
        a = math.radians(60 * i - 90)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def star(cx, cy, r1, r2):
    pts = []
    for i in range(10):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(36 * i - 90)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


# ------------------------------------------------------------------ iconos
# Zona del icono: aprox. x 55-145, y 55-128.

def waves(y0):
    s = ""
    for i, y in enumerate((y0, y0 + 11)):
        stroke = G if i == 0 else W
        s += (f'<path d="M58 {y} q 10.5 -8 21 0 t 21 0 t 21 0 t 21 0" '
              f'{stroke} stroke-width="4"/>')
    return s


def i_piscina_c():
    return (f'<text x="100" y="98" text-anchor="middle" font-family="{FONT}" '
            f'font-weight="bold" font-size="44" fill="url(#g)">C</text>' + waves(110))


def i_piscina_python():
    return (f'<text x="100" y="94" text-anchor="middle" font-family="{MONO}" '
            f'font-weight="bold" font-size="30" fill="url(#g)">&gt;&gt;&gt;</text>' + waves(110))


def i_piscina_ciber():
    shield = "M100 58 L130 69 V92 C130 110 117 121 100 128 C83 121 70 110 70 92 V69 Z"
    return (f'<path d="{shield}" {G} stroke-width="5"/>'
            f'<rect x="88" y="92" width="24" height="19" rx="3" fill="#fff"/>'
            f'<path d="M93 92 v-6 a7 7 0 0 1 14 0 v6" {W} stroke-width="4"/>'
            f'<circle cx="100" cy="101" r="3" fill="{PINK}"/>')


def i_libft():
    s = ""
    for i, (x, w) in enumerate(((66, 68), (72, 56), (60, 80))):
        y = 112 - i * 20
        fill = "url(#g)" if i == 1 else "#fff"
        s += f'<rect x="{x}" y="{y}" width="{w}" height="15" rx="3" fill="{fill}"/>'
    s += (f'<text x="100" y="104" text-anchor="middle" font-family="{MONO}" '
          f'font-weight="bold" font-size="11" fill="#1a1033">ft_</text>')
    return s


def i_reloaded():
    return (f'<path d="M126 84 A27 27 0 1 0 122 108" {G} stroke-width="6"/>'
            f'<path d="M118 70 L128 84 L112 87" {G} stroke-width="6"/>'
            f'<text x="100" y="101" text-anchor="middle" font-family="{FONT}" '
            f'font-weight="bold" font-size="18" fill="#fff">C</text>')


def i_get_next_line():
    s = ""
    for i, w in enumerate((70, 52, 62)):
        y = 70 + i * 16
        s += f'<path d="M62 {y} h{w}" {W} stroke-width="5" opacity="{0.45 if i < 2 else 1}"/>'
    s += f'<path d="M62 118 h28" {G} stroke-width="5"/>'
    s += f'<path d="M134 96 v18 h-30 m8 -8 l-8 8 l8 8" {G} stroke-width="4.5"/>'
    return s


def i_ft_printf():
    return (f'<rect x="64" y="84" width="72" height="30" rx="6" {W} stroke-width="4.5"/>'
            f'<path d="M76 84 V64 h48 v20" {W} stroke-width="4.5"/>'
            f'<rect x="76" y="104" width="48" height="22" rx="2" fill="url(#g)"/>'
            f'<text x="100" y="121" text-anchor="middle" font-family="{MONO}" '
            f'font-weight="bold" font-size="14" fill="#fff">%d</text>'
            f'<circle cx="127" cy="94" r="3" fill="{PINK}"/>')


def i_push_swap():
    s = ""
    for i, w in enumerate((26, 46, 16, 36)):
        s += f'<rect x="{78 - w}" y="{66 + i * 11}" width="{w}" height="7" rx="3" fill="url(#g)"/>'
    for i, w in enumerate((14, 24, 34, 44)):
        s += f'<rect x="122" y="{66 + i * 11}" width="{w}" height="7" rx="3" fill="#fff" opacity=".9"/>'
    s += f'<path d="M86 78 h26 m-7 -6 l7 6 l-7 6" {W} stroke-width="3.5"/>'
    s += f'<path d="M112 100 h-26 m7 -6 l-7 6 l7 6" {G} stroke-width="3.5"/>'
    return s


def i_a_maze_ing():
    walls = ("M62 60 h76 v62 h-76 z "
             "M90 60 v40 h12 "
             "M114 74 v34 "
             "M76 82 v18 "
             "M102 74 h12")
    path = "M69 67 V115 H131 V67"
    return (f'<path d="{walls}" {W} stroke-width="4"/>'
            f'<path d="{path}" {G} stroke-width="3.5" stroke-dasharray="1 7"/>'
            f'<circle cx="69" cy="67" r="4" fill="{PINK}"/>'
            f'<circle cx="131" cy="67" r="4" fill="{BLUE}"/>')


def i_born2beroot():
    s = ""
    for i in range(3):
        y = 56 + i * 19
        stroke = G if i == 1 else W
        s += f'<rect x="66" y="{y}" width="68" height="14" rx="4" {stroke} stroke-width="3.5"/>'
        s += f'<circle cx="76" cy="{y + 7}" r="2.5" fill="{PINK if i == 1 else "#fff"}"/>'
        s += f'<path d="M110 {y + 7} h15" {W} stroke-width="3"/>'
    s += (f'<text x="100" y="128" text-anchor="middle" font-family="{MONO}" '
          f'font-weight="bold" font-size="13" fill="url(#g)">root#</text>')
    return s


def i_python_module(n):
    def _icon():
        return (f'<text x="100" y="78" text-anchor="middle" font-family="{MONO}" '
                f'font-weight="bold" font-size="18" fill="#fff" opacity=".85">&gt;&gt;&gt;</text>'
                f'<text x="100" y="124" text-anchor="middle" font-family="{FONT}" '
                f'font-weight="bold" font-size="44" fill="url(#g)">{n:02d}</text>')
    return _icon


def i_python_modules():
    s = (f'<text x="100" y="74" text-anchor="middle" font-family="{MONO}" '
         f'font-weight="bold" font-size="16" fill="#fff" opacity=".85">&gt;&gt;&gt;</text>'
         f'<text x="100" y="108" text-anchor="middle" font-family="{FONT}" '
         f'font-weight="bold" font-size="30" fill="url(#g)">00–10</text>')
    # barra de progreso con los 11 módulos
    for i in range(11):
        x = 58 + i * 7.8
        s += f'<rect x="{x:.1f}" y="117" width="5.6" height="9" rx="1.5" fill="url(#g)"/>'
    return s


def i_codexion():
    s = ""
    for i, y in enumerate((70, 112)):
        stroke = G if i == 0 else W
        s += (f'<path d="M58 {y} C 80 {y}, 84 91, 100 91 C 116 91, 120 {y}, 142 {y}" '
              f'{stroke} stroke-width="4.5"/>')
    s += (f'<rect x="89" y="88" width="22" height="18" rx="3" fill="#fff"/>'
          f'<path d="M94 88 v-5 a6 6 0 0 1 12 0 v5" {W} stroke-width="3.5"/>'
          f'<circle cx="100" cy="97" r="2.6" fill="{PINK}"/>')
    return s


def i_fly_in():
    s = (f'<path d="M58 120 C 80 120, 78 92, 100 92" {G} stroke-width="3.5" stroke-dasharray="2 7"/>'
         '<g transform="translate(118 76)">'
         f'<path d="M-16 -12 L16 12 M16 -12 L-16 12" {W} stroke-width="4"/>'
         '<rect x="-7" y="-6" width="14" height="12" rx="3" fill="url(#g)"/>')
    for x, y in ((-16, -12), (16, -12), (-16, 12), (16, 12)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="9" ry="3" fill="none" stroke="#fff" stroke-width="2.5"/>'
    s += '</g>'
    s += f'<circle cx="58" cy="120" r="5" fill="{PINK}"/><path d="M140 116 l8 -14 l8 14 z" fill="{BLUE}"/>'
    return s


def i_call_me_maybe():
    return (f'<path d="M60 62 h44 a6 6 0 0 1 6 6 v20 a6 6 0 0 1 -6 6 h-30 l-10 9 v-9 h-4 '
            f'a6 6 0 0 1 -6 -6 v-20 a6 6 0 0 1 6 -6 z" {W} stroke-width="4"/>'
            f'<circle cx="72" cy="78" r="3" fill="#fff"/><circle cx="82" cy="78" r="3" fill="#fff"/>'
            f'<circle cx="92" cy="78" r="3" fill="#fff"/>'
            f'<text x="122" y="126" text-anchor="middle" font-family="{MONO}" '
            f'font-weight="bold" font-size="32" fill="url(#g)">{{ }}</text>'
            f'<path d="M110 82 q 14 0 14 14" {G} stroke-width="3.5"/>'
            f'<path d="M119 92 l5 5 l5 -5" {G} stroke-width="3.5"/>')


def i_netpractice():
    nodes = ((100, 66), (68, 112), (132, 112), (100, 98))
    s = ""
    for a, b in ((0, 3), (1, 3), (2, 3), (0, 1), (0, 2)):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        s += f'<path d="M{x1} {y1} L{x2} {y2}" {G if b == 3 else W} stroke-width="3.5" opacity="{1 if b == 3 else .5}"/>'
    for i, (x, y) in enumerate(nodes):
        fill = "url(#g)" if i == 3 else "#fff"
        s += f'<circle cx="{x}" cy="{y}" r="{9 if i == 3 else 7}" fill="{fill}"/>'
    return s


def i_pac_man():
    # Laberinto con puntos y un fantasma genérico (sin personajes de terceros).
    s = f'<path d="M60 62 h80 v62 h-80 z M80 62 v20 M120 104 v20 M60 93 h20 M120 93 h20" {W} stroke-width="4"/>'
    for x in (90, 100, 110, 120, 130):
        s += f'<circle cx="{x}" cy="78" r="2.6" fill="#fff"/>'
    for x in (70, 80, 90, 100, 110):
        s += f'<circle cx="{x}" cy="110" r="2.6" fill="#fff"/>'
    s += f'<circle cx="70" cy="78" r="5" fill="{PINK}"/>'
    s += ('<path d="M90 102 v-10 a10 10 0 0 1 20 0 v10 l-3.3 -3 l-3.3 3 l-3.4 -3 l-3.3 3 l-3.4 -3 z" '
          'fill="url(#g)" transform="translate(0 -1)"/>')
    return s


# ------------------------------------------------------------- proyectos
PROJECTS = [
    # (slug, etiqueta, icono)
    ("piscina-c", "PISCINA C", i_piscina_c),
    ("piscina-ciber", "PISCINA CIBER", i_piscina_ciber),
    ("piscina-python", "PISCINA PYTHON", i_piscina_python),
    ("libft", "LIBFT", i_libft),
    ("reloaded", "RELOADED", i_reloaded),
    ("get_next_line", "GET_NEXT_LINE", i_get_next_line),
    ("ft_printf", "FT_PRINTF", i_ft_printf),
    ("push_swap", "PUSH_SWAP", i_push_swap),
    ("a-maze-ing", "A-MAZE-ING", i_a_maze_ing),
    ("born2beroot", "BORN2BEROOT", i_born2beroot),
    ("codexion", "CODEXION", i_codexion),
    ("fly-in", "FLY-IN", i_fly_in),
    ("call-me-maybe", "CALL ME MAYBE", i_call_me_maybe),
    ("netpractice", "NETPRACTICE", i_netpractice),
    ("pac-man", "PAC-MAN", i_pac_man),
    ("python-modules", "PYTHON MODULES", i_python_modules),
] + [(f"python-{n:02d}", f"PYTHON {n:02d}", i_python_module(n)) for n in range(11)]


def badge(label, icon, bonus):
    star_svg = ""
    if bonus:
        star_svg = (f'<polygon points="{star(CX, CY + R_OUT - 4, 15, 6.5)}" fill="url(#gold)" '
                    f'stroke="#a86b00" stroke-width="1.5" stroke-linejoin="round" filter="url(#glow)"/>')
    if len(label) <= 10:
        size = 15
    elif len(label) <= 12:
        size = 13
    else:
        size = 11.5
    border = "url(#g)" if bonus else "url(#gm)"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="220" viewBox="0 0 200 220" role="img" aria-label="{label}{' (bonus)' if bonus else ''}">
<title>{label}{' (bonus)' if bonus else ''}</title>
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{BLUE}"/>
  </linearGradient>
  <linearGradient id="gm" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#b3477d"/><stop offset="1" stop-color="#3f62a8"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff3b0"/><stop offset=".45" stop-color="#ffcc33"/><stop offset="1" stop-color="#e09b00"/>
  </linearGradient>
  <radialGradient id="bg" cx=".5" cy=".38" r=".7">
    <stop offset="0" stop-color="#2a1747"/><stop offset="1" stop-color="#0c0b1d"/>
  </radialGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<polygon points="{hexagon(R_OUT)}" fill="{border}"/>
<polygon points="{hexagon(R_IN)}" fill="url(#bg)"/>
<polygon points="{hexagon(R_IN - 7)}" fill="none" stroke="#ffffff" stroke-opacity=".07" stroke-width="2"/>
<text x="{CX}" y="48" text-anchor="middle" font-family="{FONT}" font-weight="bold" font-size="12" fill="#fff" opacity=".55">42</text>
{icon()}
<rect x="28" y="137" width="144" height="26" rx="6" fill="url(#g)"/>
<text x="{CX}" y="{150 + size * 0.36:.1f}" text-anchor="middle" font-family="{FONT}" font-weight="bold" font-size="{size}" letter-spacing=".4" fill="#fff">{label}</text>
{star_svg}
</svg>
'''


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "badges"
    os.makedirs(out, exist_ok=True)
    for slug, label, icon in PROJECTS:
        for bonus in (False, True):
            name = f"{slug}{'_bonus' if bonus else ''}.svg"
            with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
                fh.write(badge(label, icon, bonus))
    print(f"{len(PROJECTS) * 2} insignias en {out}/")


if __name__ == "__main__":
    main()
