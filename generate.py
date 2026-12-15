"""Minimal handcrafted pixel-art SVG generator for 0xramin's GitHub profile.

Generates two crisp, self-contained SMIL-animated SVGs (`assets/hero.svg` and
`assets/langs.svg`) using pure SVG paths and rectangles with zero external
fonts, scripts, or third-party image services.
"""

import os

OUT_DIR = "assets"

PALETTE = {
    "bg": "#0f121a",
    "panel": "#171c28",
    "border": "#2b3348",
    "text": "#f0f4ff",
    "muted": "#7e89a3",
    "sub": "#9aa6c2",
    "shadow": "#232a3e",
    "cyan": "#58d1eb",
    "green": "#7ee787",
    "pink": "#ff7b9c",
    "amber": "#ffb86c",
    "purple": "#b392f0",
    "slate": "#5b6884",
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

WORKSTATION_COLORS = {
    "O": "#07090e",
    "M": "#9aa7c2",
    "D": "#56637f",
    "S": "#091821",
    "G": "#7ee787",
    "C": "#58d1eb",
    "K": "#343d54",
    "P": "#ff7b9c",
    "R": "#c95474",
}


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
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" aria-label="{label}">'
        f"{body}</svg>\n"
    )


def build_hero():
    W, H = 920, 240
    P = PALETTE

    # Subtle background stars (static + 3 gentle twinkling pixels)
    bg_stars = [
        (34, 34, 4, "#242c42", None),
        (216, 40, 4, "#242c42", "3.4s"),
        (868, 36, 4, P["cyan"], "2.8s"),
        (820, 152, 4, "#242c42", None),
        (46, 206, 4, "#242c42", None),
        (760, 46, 4, "#242c42", "4.0s"),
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

    # Workstation sprite on the left
    px = 7
    wx, wy = 48, 72
    parts = sprite_paths(WORKSTATION, wx, wy, px)
    sprite_svg = [f'<path d="{parts[k]}" fill="{WORKSTATION_COLORS[k]}"/>' for k in WORKSTATION_COLORS if k in parts]

    # Blinking cursor inside CRT screen (row 5, col 5)
    sprite_svg.append(
        f'<rect x="{wx + 5 * px}" y="{wy + 5 * px}" width="{px}" height="{px}" fill="{P["cyan"]}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect>'
    )

    # Gentle rising coffee steam pixels above mug (cols 15 and 17)
    for idx, (scol, begin) in enumerate([(15, "0s"), (17, "-1.1s")]):
        stx = wx + scol * px
        sty = wy + 8 * px
        sprite_svg.append(
            f'<rect x="{stx}" y="{sty}" width="{px - 2}" height="{px - 2}" fill="{P["text"]}">'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -7;0 -14" dur="2.2s" begin="{begin}" calcMode="discrete" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.85;0.45;0" dur="2.2s" begin="{begin}" '
            f'calcMode="discrete" repeatCount="indefinite"/></rect>'
        )

    # Right typography
    tx = 248
    tagline = "I BUILD WHAT I NEED."
    cur_x = tx + text_width(tagline, 3) + 8

    badge_txt = "OPEN SOURCE"
    badge_w = text_width(badge_txt, 2) + 24
    badge_x = W - 40 - badge_w

    body = [
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{P["bg"]}" '
        f'stroke="{P["border"]}" stroke-width="2"/>',
        f'<rect x="218" y="28" width="2" height="{H - 56}" fill="#1c2233"/>',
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
        f'<rect x="{badge_x}" y="187" width="{badge_w}" height="28" rx="7" fill="{P["panel"]}" '
        f'stroke="{P["border"]}" stroke-width="2"/>',
        f'<path d="{text_path(badge_txt, badge_x + 12, 194, 2)}" fill="{P["cyan"]}"/>',
    ]
    return wrap_svg(W, H, "".join(body), "Ramin (0xramin) - I build what I need.")


def build_langs():
    W, H = 920, 82
    P = PALETTE
    langs = [
        ("C++", 41.4, P["pink"]),
        ("JS", 18.0, P["amber"]),
        ("C", 14.9, P["cyan"]),
        ("TS", 8.9, P["green"]),
        ("HTML", 6.8, P["purple"]),
        ("OTHER", 10.0, P["sub"]),
    ]

    bx, by = 28, 18
    segs, sw, gap = 108, 6, 2  # 108 * 8 - 2 = 862px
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

    # Legend centered cleanly below bar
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
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{P["bg"]}" '
        f'stroke="{P["border"]}" stroke-width="2"/>',
        *bar_parts,
        *legend_svg,
    ]
    summary = ", ".join(f"{n} {p:.1f}%" for n, p, _ in langs)
    return wrap_svg(W, H, "".join(body), f"Languages: {summary}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = {
        "hero.svg": build_hero(),
        "langs.svg": build_langs(),
        "spacer.svg": '<svg xmlns="http://www.w3.org/2000/svg" width="1" height="1"/>\n',
    }
    for name, content in files.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"{path}: {len(content) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
