"""Generate the complete animated pixel-art GitHub profile SVGs for 0xramin.

Uses `pixel_profile.py` for the banner, status card, divider, and footer, and
extends the same pixel font, palette, SMIL animations, and retro window style to
render featured repository cards, a segmented language bar, and a contact card.
"""

import argparse
import json
import os
import random
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import pixel_profile as pp  # noqa: E402

STAR_SPRITE = [
    "...#...",
    "...#...",
    "..###..",
    "#######",
    ".#####.",
    "..###..",
    ".##.##.",
]

MAIL_SPRITE = [
    "OOOOOOOOOOO",
    "OYYYYYYYYYO",
    "OYOYYYYYOYO",
    "OYYOYYYOYYO",
    "OYYYOYOYYYO",
    "OYYYYOYYYYO",
    "OYYYYYYYYYO",
    "OOOOOOOOOOO",
]

FOLDER_SPRITE = [
    ".OOOO....",
    "OYYYYO...",
    "OYYYYOOOO",
    "OYYYYYYYO",
    "OYYYYYYYO",
    "OYYYYYYYO",
    "OOOOOOOOO",
]


def wrap_pixel_text(text, max_width, px, max_lines=2):
    """Wrap pixel text by words to fit within `max_width`."""
    words = pp.clean(text).split()
    lines = []
    cur = ""
    for word in words:
        cand = word if not cur else f"{cur} {word}"
        if pp.text_width(cand, px) <= max_width:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]


def small_chip(x, y, label, color, px=2):
    """Compact pixel badge used inside repo card headers."""
    label = pp.clean(label)
    tw = pp.text_width(label, px)
    w = tw + 20
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="7" fill="{color}"/>'
        f'<path d="{pp.text_path(label, x + 10, y + 6, px)}" fill="{pp.INK}"/>'
    ), w


def section_projects(cfg, out_dir):
    """Render a matching retro header bar for the featured projects grid."""
    W, H = 1200, 68
    cx, cy, cw, ch = 24, 8, W - 48, 52
    folder = pp.sprite_paths(FOLDER_SPRITE, cx + 22, cy + 12, 4)
    title = "FEATURED PROJECTS"
    count_label = f'{len(cfg.get("projects", []))} REPOS'
    badge, bw = small_chip(0, 0, count_label, pp.CYAN)
    body = [
        f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="16" fill="{pp.CARD}" '
        f'stroke="{pp.CARD_LINE}" stroke-width="2"/>',
        f'<path d="{folder["O"]}" fill="{pp.PINK}"/>',
        f'<path d="{folder["Y"]}" fill="{pp.YELLOW}"/>',
        f'<path d="{pp.text_path(">", cx + 72, cy + 19, 2)}" fill="{pp.PINK}"/>',
        f'<path d="{pp.text_path(title, cx + 92, cy + 19, 2)}" fill="{pp.CREAM}"/>',
        f'<g transform="translate({cx + cw - bw - 18} {cy + 13})">{badge}</g>',
    ]
    out = pp.svg(W, H, "".join(body), "Featured repositories")
    _write_svg(out_dir, "section-projects.svg", out)


def repo_card(repo, idx, out_dir):
    """Render a 580x204 pixel-art repository card."""
    W, H = 580, 204
    cx, cy, cw, ch = 10, 8, W - 20, H - 20
    colors = [pp.CYAN, pp.PINK, pp.MINT, pp.YELLOW, pp.LAVENDER, pp.PEACH, pp.SAKURA, pp.CYAN]
    accent = colors[idx % len(colors)]

    name = pp.clean(repo["name"])
    lang = pp.clean(repo.get("lang", "CODE"))
    stars = int(repo.get("stars", 0))
    tag = pp.clean(repo.get("tag", "OPEN SOURCE"))
    desc = repo.get("desc", "")

    body = [
        '<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="125%">'
        '<feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000000" flood-opacity="0.32"/>'
        "</filter></defs>",
        f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="20" fill="{pp.CARD}" '
        f'stroke="{pp.CARD_LINE}" stroke-width="2" filter="url(#sh)"/>',
        # Window controls
        f'<rect x="{cx + 20}" y="{cy + 16}" width="10" height="10" rx="3" fill="{pp.PINK}"/>',
        f'<rect x="{cx + 36}" y="{cy + 16}" width="10" height="10" rx="3" fill="{pp.YELLOW}"/>',
        f'<rect x="{cx + 52}" y="{cy + 16}" width="10" height="10" rx="3" fill="{pp.MINT}"/>',
        f'<path d="{pp.text_path(f"0{idx + 1}.DIR", cx + 76, cy + 14, 2)}" fill="{pp.MUTED}"/>',
        f'<rect x="{cx}" y="{cy + 42}" width="{cw}" height="2" fill="{pp.CARD_LINE}"/>',
    ]

    # Top-right: stars + language badge
    lang_badge, lw = small_chip(0, 0, lang, accent)
    lang_x = cx + cw - lw - 16
    body.append(f'<g transform="translate({lang_x} {cy + 8})">{lang_badge}</g>')

    star_str = str(stars)
    star_tw = pp.text_width(star_str, 2)
    star_sprite_w = 14
    star_x = lang_x - star_tw - star_sprite_w - 22
    star_path = pp.sprite_paths(STAR_SPRITE, star_x, cy + 14, 2)["#"]
    body.append(f'<path d="{star_path}" fill="{pp.YELLOW}"/>')
    body.append(f'<path d="{pp.text_path(star_str, star_x + star_sprite_w + 6, cy + 14, 2)}" fill="{pp.CREAM}"/>')

    # Repo title
    title_px = pp.fit_px(name, cw - 80, 3, 2)
    title_y = cy + 62 + (3 - title_px) * 3
    body.append(f'<path d="{pp.text_path(">", cx + 22, cy + 62, 3)}" fill="{accent}"/>')
    body.append(f'<path d="{pp.text_path(name, cx + 48, title_y, title_px)}" fill="{pp.CREAM}"/>')

    # Description (2 lines max)
    lines = wrap_pixel_text(desc, cw - 48, 2, max_lines=2)
    for li, line in enumerate(lines):
        body.append(f'<path d="{pp.text_path(line, cx + 22, cy + 100 + li * 22, 2)}" fill="{pp.LAVENDER}"/>')

    # Footer bar inside card
    fy = cy + 154
    blink_begin = f"{(idx * 0.35):.2f}s"
    body.append(
        f'<rect x="{cx + 22}" y="{fy + 2}" width="10" height="10" fill="{pp.MINT}">'
        f'<animate attributeName="opacity" values="1;0.2;1" dur="1.4s" begin="-{blink_begin}" '
        f'calcMode="discrete" repeatCount="indefinite"/></rect>'
    )
    body.append(f'<path d="{pp.text_path(tag, cx + 42, fy, 2)}" fill="{pp.MUTED}"/>')

    open_txt = "OPEN ->"
    open_x = cx + cw - pp.text_width(open_txt, 2) - 22
    body.append(f'<path d="{pp.text_path(open_txt, open_x, fy, 2)}" fill="{pp.CYAN}"/>')

    # Subtle animated sparkle in card corner
    rng = random.Random(100 + idx)
    sx = cx + cw - 34
    sy = cy + 56 + rng.randint(0, 14)
    body.append(pp.sparkle(sx, sy, 3, accent, round(2.2 + (idx % 3) * 0.5, 1), round(idx * 0.4, 1)))

    label = f"{repo['name']} - {repo.get('desc', '')} ({stars} stars, {repo.get('lang', '')})"
    filename = f"repo-{repo['name']}.svg"
    _write_svg(out_dir, filename, pp.svg(W, H, "".join(body), label))


def languages_card(cfg, out_dir):
    """Render a 1200x216 retro window with an animated segmented pixel language bar."""
    W, H = 1200, 216
    cx, cy, cw, ch = 24, 12, W - 48, H - 28
    langs = cfg.get("languages", [])
    palette = [pp.PINK, pp.YELLOW, pp.CYAN, pp.MINT, pp.LAVENDER, pp.PEACH]

    body = [
        '<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="125%">'
        '<feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="0.35"/>'
        "</filter></defs>",
        f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="24" fill="{pp.CARD}" '
        f'stroke="{pp.CARD_LINE}" stroke-width="2" filter="url(#sh)"/>',
        f'<rect x="{cx + 24}" y="{cy + 20}" width="14" height="14" rx="4" fill="{pp.PINK}"/>',
        f'<rect x="{cx + 46}" y="{cy + 20}" width="14" height="14" rx="4" fill="{pp.YELLOW}"/>',
        f'<rect x="{cx + 68}" y="{cy + 20}" width="14" height="14" rx="4" fill="{pp.MINT}"/>',
        f'<path d="{pp.text_path("LANGUAGES.EXE", (W - pp.text_width("LANGUAGES.EXE", 2)) // 2, cy + 20, 2)}" fill="{pp.MUTED}"/>',
        f'<path d="{pp.text_path("PUBLIC REPOS", cx + cw - pp.text_width("PUBLIC REPOS", 2) - 24, cy + 20, 2)}" fill="{pp.MUTED}"/>',
        f'<rect x="{cx}" y="{cy + 54}" width="{cw}" height="2" fill="{pp.CARD_LINE}"/>',
    ]

    # Segmented pixel bar
    bx, by = cx + 36, cy + 80
    segs, sw, gap = 67, 12, 4  # 67 * 16 - 4 = 1068px; cw - 72 = 1080px
    total_bar_w = segs * (sw + gap) - gap
    body.append(
        f'<rect x="{bx - 6}" y="{by - 6}" width="{total_bar_w + 12}" height="38" rx="9" '
        f'fill="{pp.PANEL}" stroke="{pp.CARD_LINE}" stroke-width="2"/>'
    )

    # Assign segments proportionally while guaranteeing at least 1 segment per non-zero language
    total_pct = sum(pct for _, pct in langs) or 100.0
    counts = [max(1, round((pct / total_pct) * segs)) for _, pct in langs]
    while sum(counts) > segs:
        idx = max(range(len(counts)), key=lambda i: counts[i])
        counts[idx] -= 1
    while sum(counts) < segs:
        idx = max(range(len(counts)), key=lambda i: langs[i][1] - (counts[i] * total_pct / segs))
        counts[idx] += 1

    seg_paths = []
    pos = 0
    for i, count in enumerate(counts):
        d = "".join(f"M{bx + (pos + j) * (sw + gap)} {by}h{sw}v26h{-sw}z" for j in range(count))
        begin = round(i * 0.25, 2)
        seg_paths.append(
            f'<path d="{d}" fill="{palette[i % len(palette)]}">'
            f'<animate attributeName="opacity" values="1;0.78;1" dur="3.0s" begin="-{begin}s" '
            f'calcMode="discrete" repeatCount="indefinite"/></path>'
        )
        pos += count
    body.append("".join(seg_paths))

    # Legend row
    ly = cy + 138
    items = []
    for i, (name, pct) in enumerate(langs):
        label = pp.clean(f"{name} {pct:.1f}%")
        tw = pp.text_width(label, 2)
        items.append((label, tw + 24, palette[i % len(palette)]))
    legend_gap = 28
    total_legend_w = sum(w for _, w, _ in items) + legend_gap * max(0, len(items) - 1)
    lx = (W - total_legend_w) // 2
    for label, w, col in items:
        body.append(f'<rect x="{lx}" y="{ly}" width="14" height="14" rx="3" fill="{col}"/>')
        body.append(f'<path d="{pp.text_path(label, lx + 22, ly, 2)}" fill="{pp.CREAM}"/>')
        lx += w + legend_gap

    summary = ", ".join(f"{name} {pct:.1f}%" for name, pct in langs)
    _write_svg(out_dir, "languages.svg", pp.svg(W, H, "".join(body), f"Languages: {summary}"))


def contact_card(cfg, out_dir):
    """Render a 1200x108 retro contact bar."""
    W, H = 1200, 108
    cx, cy, cw, ch = 24, 10, W - 48, H - 24
    email = pp.clean(cfg.get("email", "78ramin@gmail.com"))

    mail = pp.sprite_paths(MAIL_SPRITE, cx + 28, cy + 26, 4)
    prompt_x = cx + 92
    cursor_x = prompt_x + pp.text_width(email, 3) + 10

    btn, bw = pp.chip(0, 0, "MAIL ME *", pp.PINK)
    body = [
        '<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="125%">'
        '<feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000000" flood-opacity="0.32"/>'
        "</filter></defs>",
        f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="20" fill="{pp.CARD}" '
        f'stroke="{pp.CARD_LINE}" stroke-width="2" filter="url(#sh)"/>',
        f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" '
        f'dur="2.0s" calcMode="discrete" repeatCount="indefinite"/>'
        f'<path d="{mail["O"]}" fill="{pp.INK}"/>'
        f'<path d="{mail["Y"]}" fill="{pp.CYAN}"/></g>',
        f'<path d="{pp.text_path("> COMMS.EXE // DIRECT MAIL", prompt_x, cy + 20, 2)}" fill="{pp.MUTED}"/>',
        f'<path d="{pp.text_path(email, prompt_x, cy + 44, 3)}" fill="{pp.CYAN}"/>',
        f'<rect x="{cursor_x}" y="{cy + 44}" width="12" height="21" fill="{pp.CYAN}">'
        f'<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>',
        f'<g transform="translate({cx + cw - bw - 26} {cy + 26})">{btn}</g>',
    ]
    _write_svg(out_dir, "contact.svg", pp.svg(W, H, "".join(body), f"Email {cfg.get('email', '')}"))


def _write_svg(out_dir, name, content):
    path = os.path.join(out_dir, name)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"{name}: {len(content) / 1024:.1f} KB")


def main():
    parser = argparse.ArgumentParser(description="Generate pixel-art SVGs for 0xramin profile.")
    parser.add_argument("--config", default="profile.json", help="Path to profile.json")
    parser.add_argument("--out", default="assets", help="Output directory for generated SVGs")
    parser.add_argument("--theme", choices=sorted(pp.THEMES), help="Override theme")
    parser.add_argument("--character", choices=sorted(pp.CHARACTERS), help="Override mascot")
    args = parser.parse_args()

    with open(args.config, encoding="utf-8") as f:
        cfg = json.load(f)

    if args.theme:
        cfg["theme"] = args.theme
    if args.character:
        cfg["character"] = args.character

    pp_cfg = {k: cfg[k] for k in pp.DEFAULTS if k in cfg}
    merged = dict(pp.DEFAULTS)
    merged.update(pp_cfg)

    pp.OUT = args.out
    pp.CHARACTER = merged["character"]
    pp.apply_theme(merged["theme"])
    os.makedirs(args.out, exist_ok=True)

    # Core pixel-profile SVGs
    pp.banner(merged)
    pp.status_card(merged)
    pp.divider()
    pp.footer(merged)

    # Extended 0xramin pixel-art SVGs
    section_projects(cfg, args.out)
    for idx, repo in enumerate(cfg.get("projects", [])):
        repo_card(repo, idx, args.out)
    languages_card(cfg, args.out)
    contact_card(cfg, args.out)


if __name__ == "__main__":
    main()
