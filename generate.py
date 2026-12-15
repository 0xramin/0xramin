"""Minimal handcrafted pixel-art SVG generator for 0xramin's GitHub profile.

Generates transparent-background light and dark SVG variants (`hero-light.svg`,
`hero-dark.svg`, `langs-light.svg`, `langs-dark.svg`, plus `spacer.svg`) using
pure SVG paths, rectangles, and SMIL animations with zero external dependencies.
"""

import os

OUT_DIR = "assets"

THEMES = {
    "light": {
        "border": "#d0d7de",
        "divider": "#e5e7eb",
        "star": "#d0d7de",
        "text": "#1f2328",
        "muted": "#656d76",
        "sub": "#57606a",
        "shadow": "#d8dee4",
        "cyan": "#0969da",
        "green": "#1a7f37",
        "steam": "#656d76",
        "ws": {
            "O": "#1f2328",
            "M": "#d8dee4",
            "D": "#8c959f",
            "S": "#0d1b24",
            "G": "#3fb950",
            "C": "#58d1eb",
            "K": "#6e7781",
            "P": "#e11d48",
            "R": "#9f1239",
        },
        "lang_colors": {
            "C++": "#e11d48",
            "JS": "#d97706",
            "C": "#0969da",
            "TS": "#1a7f37",
            "HTML": "#8250df",
            "OTHER": "#656d76",
        },
    },
    "dark": {
        "border": "#30363d",
        "divider": "#21262d",
        "star": "#30363d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "sub": "#9aa6c2",
        "shadow": "#21262d",
        "cyan": "#58d1eb",
        "green": "#7ee787",
        "steam": "#e6edf3",
        "ws": {
            "O": "#07090e",
            "M": "#9aa7c2",
            "D": "#56637f",
            "S": "#091821",
            "G": "#7ee787",
            "C": "#58d1eb",
            "K": "#343d54",
            "P": "#ff7b9c",
            "R": "#c95474",
        },
        "lang_colors": {
            "C++": "#ff7b9c",
            "JS": "#ffb86c",
            "C": "#58d1eb",
            "TS": "#7ee787",
            "HTML": "#b392f0",
            "OTHER": "#8b949e",
        },
    },
}

# 5x7 crisp pixel font
FONT = {
    "A": [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
    "B": ["#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "],
    "C": [" ### ", "#   #", "#    ", "#    ", "#    ", "#   #", " ### "],
    "D": ["#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "],
    "E": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"],
    "F": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "],
    "G": [" ### ", "#   #", "#    ", "# ###", "#   #", "#   #", " ####"],
    "H": ["#   #", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
    "I": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "#####"],
    "J": ["  ###", "   # ", "   # ", "   # ", "   # ", "#  # ", " ##  "],
    "K": ["#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"],
    "L": ["#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"],
    "M": ["#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"],
    "N": ["#   #", "##  #", "# # #", "#  ##", "#   #", "#   #", "#   #"],
    "O": [" ### ", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
    "P": ["#### ", "#   #", "#   #", "#### ", "#    ", "#    ", "#    "],
    "Q": [" ### ", "#   #", "#   #", "#   #", "# # #", "#  # ", " ## #"],
    "R": ["#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"],
    "S": [" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "],
    "T": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  "],
    "U": ["#   #", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
    "V": ["#   #", "#   #", "#   #", "#   #", "#   #", " # # ", "  #  "],
    "W": ["#   #", "#   #", "#   #", "# # #", "# # #", "## ##", "#   #"],
    "X": ["#   #", "#   #", " # # ", "  #  ", " # # ", "#   #", "#   #"],
    "Y": ["#   #", "#   #", " # # ", "  #  ", "  #  ", "  #  ", "  #  "],
    "Z": ["#####", "    #", "   # ", "  #  ", " #   ", "#    ", "#####"],
    "0": [" ### ", "#   #", "#  ##", "# # #", "##  #", "#   #", " ### "],
    "1": ["  #  ", " ##  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "],
    "2": [" ### ", "#   #", "    #", "   # ", "  #  ", " #   ", "#####"],
    "3": ["#####", "   # ", "  #  ", "   # ", "    #", "#   #", " ### "],
    "4": ["   # ", "  ## ", " # # ", "#  # ", "#####", "   # ", "   # "],
    "5": ["#####", "#    ", "#### ", "    #", "    #", "#   #", " ### "],
    "6": ["  ## ", " #   ", "#    ", "#### ", "#   #", "#   #", " ### "],
    "7": ["#####", "    #", "   # ", "  #  ", " #   ", " #   ", " #   "],
    "8": [" ### ", "#   #", "#   #", " ### ", "#   #", "#   #", " ### "],
    "9": [" ### ", "#   #", "#   #", " ####", "    #", "   # ", " ##  "],
    " ": ["     "] * 7,
    ".": ["     "] * 5 + [" ##  ", " ##  "],
    ",": ["     "] * 5 + ["  #  ", " #   "],
    ":": ["     ", " ##  ", " ##  ", "     ", " ##  ", " ##  ", "     "],
    "/": ["    #", "    #", "   # ", "  #  ", " #   ", "#    ", "#    "],
    "-": ["     ", "     ", "     ", "#####", "     ", "     ", "     "],
    "+": ["     ", "  #  ", "  #  ", "#####", "  #  ", "  #  ", "     "],
    "&": [" ##  ", "#  # ", "# #  ", " #   ", "# # #", "#  # ", " ## #"],
    "@": [" ### ", "#   #", "# ###", "# # #", "# ###", "#    ", " ####"],
    "%": ["##  #", "##  #", "   # ", "  #  ", " #   ", "#  ##", "#  ##"],
    "·": ["     ", "     ", "     ", "  #  ", "     ", "     ", "     "],
}

# 22x15 pixel workstation: CRT monitor + keyboard + steaming coffee mug
WORKSTATION = [
    ".OOOOOOOOOOOO.........",
    "OMMMMMMMMMMMMO........",
    "OMSSSSSSSSSSMO........",
    "OMSCCCCCCCCSMO........",
    "OMSSGGGGGGSSMO........",
    "OMSGGSSSSSSSMO........",
    "OMSSSSSSSSSSMO........",
    "ODDDDDDDDDDGDO........",
    ".OOOOOOOOOOOO.........",
    "....OODDOO............",
    "..OODDDDDDOO...OOOO...",
    "..............OPPPPOO.",
    "..............OPPPPO.O",
    ".OKKKKKKKKKKO.OPRRROO.",
    "DDDDDDDDDDDDDDDDDDDDDD",
]


def text_width(text, px, gap=1):
    return (len(text) * (5 + gap) - gap) * px


def text_path(text, x, y, px, gap=1):
    d = []
    cx = x
    for ch in text.upper():
        for r, row in enumerate(FONT.get(ch, FONT[" "])):
            c = 0
            while c < 5:
                if row[c] == "#":
                    start = c
                    while c < 5 and row[c] == "#":
                        c += 1
                    w = (c - start) * px
                    d.append(f"M{cx + start * px} {y + r * px}h{w}v{px}h{-w}z")
                else:
                    c += 1
        cx += (5 + gap) * px
    return "".join(d)


def sprite_paths(rows, x, y, px):
    out = {}
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            key = row[c]
            if key == ".":
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == key:
                c += 1
            w = (c - start) * px
            out.setdefault(key, []).append(f"M{x + start * px} {y + r * px}h{w}v{px}h{-w}z")
    return {k: "".join(v) for k, v in out.items()}


def wrap_svg(w, h, body, label):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
        f"{body}</svg>\n"
    )


def build_hero(theme_name):
    W, H = 920, 240
    P = THEMES[theme_name]
    ws_colors = P["ws"]

    bg_stars = [
        (34, 34, 4, P["star"], None),
        (206, 40, 4, P["star"], "3.4s"),
        (868, 36, 4, P["cyan"], "2.8s"),
        (820, 152, 4, P["star"], None),
        (46, 206, 4, P["star"], None),
        (760, 46, 4, P["star"], "4.0s"),
    ]
    star_svg = []
    for sx, sy, sz, col, dur in bg_stars:
        if dur:
            star_svg.append(
                f'<rect x="{sx}" y="{sy}" width="{sz}" height="{sz}" fill="{col}">'
                f'<animate attributeName="opacity" values="0.9;0.2;0.9" dur="{dur}" '
                f'calcMode="discrete" repeatCount="indefinite"/></rect>'
            )
        else:
            star_svg.append(f'<rect x="{sx}" y="{sy}" width="{sz}" height="{sz}" fill="{col}"/>')

    px = 7
    wx, wy = 48, 72
    parts = sprite_paths(WORKSTATION, wx, wy, px)
    sprite_svg = [f'<path d="{parts[k]}" fill="{ws_colors[k]}"/>' for k in ws_colors if k in parts]

    sprite_svg.append(
        f'<rect x="{wx + 5 * px}" y="{wy + 5 * px}" width="{px}" height="{px}" fill="{ws_colors["C"]}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect>'
    )

    for scol, begin in [(15, "0s"), (17, "-1.1s")]:
        stx = wx + scol * px
        sty = wy + 8 * px
        sprite_svg.append(
            f'<rect x="{stx}" y="{sty}" width="{px - 2}" height="{px - 2}" fill="{P["steam"]}">'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -7;0 -14" dur="2.2s" begin="{begin}" calcMode="discrete" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.75;0.4;0" dur="2.2s" begin="{begin}" '
            f'calcMode="discrete" repeatCount="indefinite"/></rect>'
        )

    tx = 248
    tagline = "I BUILD WHAT I NEED."
    cur_x = tx + text_width(tagline, 3) + 8

    badge_txt = "OPEN SOURCE"
    badge_w = text_width(badge_txt, 2) + 24
    badge_x = W - 40 - badge_w

    body = [
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="none" '
        f'stroke="{P["border"]}" stroke-width="1.5"/>',
        '<g shape-rendering="crispEdges">',
        f'<rect x="218" y="28" width="1.5" height="{H - 56}" fill="{P["divider"]}"/>',
        *star_svg,
        *sprite_svg,
        f'<path d="{text_path("0XRAMIN // TABRIZ", tx, 38, 2)}" fill="{P["muted"]}"/>',
        f'<path d="{text_path("RAMIN", tx + 3, 69, 6)}" fill="{P["shadow"]}"/>',
        f'<path d="{text_path("RAMIN", tx, 66, 6)}" fill="{P["text"]}"/>',
        f'<path d="{text_path(tagline, tx, 128, 3)}" fill="{P["cyan"]}"/>',
        f'<rect x="{cur_x}" y="128" width="12" height="21" fill="{P["cyan"]}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>',
        f'<path d="{text_path("SYSTEMS, NETWORKS & SIMULATIONS", tx, 164, 2)}" fill="{P["sub"]}"/>',
        f'<rect x="{tx}" y="196" width="10" height="10" fill="{P["green"]}">'
        f'<animate attributeName="opacity" values="1;0.3;1" dur="1.6s" calcMode="discrete" repeatCount="indefinite"/></rect>',
        f'<path d="{text_path("ONLINE", tx + 18, 194, 2)}" fill="{P["green"]}"/>',
        f'<path d="{text_path("·", tx + 98, 194, 2)}" fill="{P["muted"]}"/>',
        f'<path d="{text_path("78RAMIN@GMAIL.COM", tx + 116, 194, 2)}" fill="{P["text"]}"/>',
        '</g>',
        f'<rect x="{badge_x}" y="187" width="{badge_w}" height="28" rx="7" fill="none" '
        f'stroke="{P["border"]}" stroke-width="1.5"/>',
        f'<path d="{text_path(badge_txt, badge_x + 12, 194, 2)}" fill="{P["cyan"]}" shape-rendering="crispEdges"/>',
    ]
    return wrap_svg(W, H, "".join(body), "Ramin (0xramin) - I build what I need.")


def build_langs(theme_name):
    W, H = 920, 82
    P = THEMES[theme_name]
    lc = P["lang_colors"]
    langs = [
        ("C++", 41.4, lc["C++"]),
        ("JS", 18.0, lc["JS"]),
        ("C", 14.9, lc["C"]),
        ("TS", 8.9, lc["TS"]),
        ("HTML", 6.8, lc["HTML"]),
        ("OTHER", 10.0, lc["OTHER"]),
    ]

    bx, by = 28, 18
    segs, sw, gap = 108, 6, 2
    total_pct = sum(p for _, p, _ in langs)
    counts = [max(1, round((p / total_pct) * segs)) for _, p, _ in langs]
    while sum(counts) > segs:
        idx = max(range(len(counts)), key=lambda i: counts[i])
        counts[idx] -= 1
    while sum(counts) < segs:
        idx = max(range(len(counts)), key=lambda i: langs[i][1] - (counts[i] * total_pct / segs))
        counts[idx] += 1

    bar_parts = []
    pos = 0
    for (_, _, col), count in zip(langs, counts):
        d = "".join(f"M{bx + (pos + j) * (sw + gap)} {by}h{sw}v14h{-sw}z" for j in range(count))
        bar_parts.append(f'<path d="{d}" fill="{col}"/>')
        pos += count

    items = []
    for name, pct, col in langs:
        label = f"{name} {pct:.1f}%"
        items.append((label, text_width(label, 2) + 20, col))
    lgap = 24
    total_lw = sum(w for _, w, _ in items) + lgap * (len(items) - 1)
    lx = (W - total_lw) // 2
    ly = 48
    legend_svg = []
    for label, w, col in items:
        legend_svg.append(f'<rect x="{lx}" y="{ly + 1}" width="12" height="12" rx="2" fill="{col}"/>')
        legend_svg.append(f'<path d="{text_path(label, lx + 20, ly, 2)}" fill="{P["text"]}"/>')
        lx += w + lgap

    body = [
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="none" '
        f'stroke="{P["border"]}" stroke-width="1.5"/>',
        '<g shape-rendering="crispEdges">',
        *bar_parts,
        *legend_svg,
        '</g>',
    ]
    summary = ", ".join(f"{n} {p:.1f}%" for n, p, _ in langs)
    return wrap_svg(W, H, "".join(body), f"Languages: {summary}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = {
        "hero-light.svg": build_hero("light"),
        "hero-dark.svg": build_hero("dark"),
        "langs-light.svg": build_langs("light"),
        "langs-dark.svg": build_langs("dark"),
        "spacer.svg": '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1"/>\n',
    }
    for name, content in files.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"{path}: {len(content) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
