"""Draw the TharwaFX logo set as plain SVG paths, from the brand sheet (TharwaFX_Logo_Brand_UI.pdf).

The ث icon is geometry: three rising bars and the ر stroke traced from the brand deck. "TharwaFX" is set in
Satoshi Black and ثروة للتداول in KO Ghorab, stretched with kashida to the exact width of the English. Both are
turned into outlines here, so the site ships no logo font (KO Ghorab is licensed for personal use only).

Needs fonttools and uharfbuzz; run it once when the logo changes and commit the SVGs it writes:

    python build/make_logo.py <Satoshi-Black.ttf> <ko-ghorab.otf>    -> src/assets/brand/*.svg
"""
import os
import sys

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "src", "assets", "brand")

GREEN, DEEP, WHITE, INK = "#34E834", "#1C9E2A", "#FFFFFF", "#0A0D12"

# Icon, in its own units: 296.5 wide, 358 tall. One bar width, one gap, one rise per step.
BARS = [(110, 109, 46.5, 109), (180, 55, 46.5, 163), (250, 0, 46.5, 164)]
STROKE = ("M30.1 357.4C34.3 356.2 39.4 352.6 42.1 349C43.6 347 45.5 343.4 46.6 340.6C49 334.4 53.8 324.8 57.3 319.2"
          "C65 307.1 75 297.8 85 293.5C90.5 291.1 90.8 291 95 290C101.5 288.4 98.6 288.4 169.5 288.3L234.1 288.1"
          "L239.4 287.3C248.5 285.9 252.1 285 258.2 282.5C281.5 272.8 294.6 252.5 296 223.9C296.4 215.7 296.5 188 296.5 187"
          "L250 187C250 189 249.6 189.2 249.5 206.4C249.4 222.3 249.3 225.2 248.9 227.1C247.5 234.2 245.1 237.6 239.6 239.8"
          "C235.5 241.4 240 241.3 166.8 241.5C130.2 241.6 99.9 241.8 99.4 241.9C98.8 242 96.8 242.3 94.9 242.5"
          "C73.2 245.6 57.1 253 40.6 267.4C27.3 279.1 14.6 297.2 6 316.9C5.3 318.5 4.1 321.1 3.5 322.5"
          "C0.2 329.7 -0.5 336.3 1.5 342.3C4.2 350.3 11.6 356.7 19.7 358C22.3 358.4 27.6 358.1 30.1 357.4Z")
ICON_W, ICON_H = 296.5, 358

# Lockup, measured on the logo versions sheet in icon units.
TEXT_X = 358              # gap between icon and words
EN_TOP, EN_BOTTOM = -2, 136
AR_TOP, AR_BOTTOM = 176, 358


def bars(fill):
    return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>' for x, y, w, h in BARS)


def icon(white, green, dx=0, dy=0, k=1):
    t = f' transform="translate({dx:g} {dy:g}) scale({k:g})"' if (dx or dy or k != 1) else ""
    return f'<g{t}>{bars(green)}<path d="{STROKE}" fill="{white}"/></g>'


def shape(path, text, features=None):
    blob = hb.Blob.from_file_path(path)
    font = hb.Font(hb.Face(blob))
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, features or {})
    return list(zip(buf.glyph_infos, buf.glyph_positions))


def outline(path, runs):
    """Outline shaped runs [(text, colour)] set one after another; returns (svg paths per colour, ink bounds) in font units."""
    font = TTFont(path)
    gs, order = font.getGlyphSet(), font.getGlyphOrder()
    x, parts, bounds = 0, [], None
    for text, colour in runs:
        pen = SVGPathPen(gs)
        for info, pos in shape(path, text):
            name = order[info.codepoint]
            tp = TransformPen(pen, (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset))
            gs[name].draw(tp)
            bp = BoundsPen(gs)
            gs[name].draw(TransformPen(bp, (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)))
            if bp.bounds:
                b = bp.bounds
                bounds = b if bounds is None else (min(bounds[0], b[0]), min(bounds[1], b[1]), max(bounds[2], b[2]), max(bounds[3], b[3]))
            x += pos.x_advance
        parts.append((pen.getCommands(), colour))
    return parts, bounds


def place(parts, bounds, left, top, width=None, height=None):
    """Scale the outlined text into a box: exact width (and height if given, else keep proportion)."""
    bw, bh = bounds[2] - bounds[0], bounds[3] - bounds[1]
    sx = width / bw if width else height / bh
    sy = height / bh if height else sx
    tx, ty = left - bounds[0] * sx, top - bounds[1] * sy
    return "".join(f'<path transform="matrix({sx:.5f} 0 0 {sy:.5f} {tx:.2f} {ty:.2f})" d="{d}" fill="{c}"/>' for d, c in parts)


def english(satoshi, white, green):
    return outline(satoshi, [("Tharwa", white), ("FX", green)])


def arabic(ghorab, white, width, height):
    """ثروة للتداول with as many kashida after ث as bring it closest to the target proportion."""
    best = None
    for n in range(0, 12):
        parts, b = outline(ghorab, [("ث" + "ـ" * n + "روة للتداول", white)])
        ratio = (b[2] - b[0]) / (b[3] - b[1])
        err = abs(ratio - width / height)
        if best is None or err < best[0]:
            best = (err, parts, b)
    return best[1], best[2]


def svg(view_w, view_h, body, x0=0, y0=0, title="TharwaFX"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:g} {y0:g} {view_w:g} {view_h:g}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')


def main(satoshi, ghorab):
    os.makedirs(OUT, exist_ok=True)
    en_w = None

    def lockup(white, green):
        nonlocal en_w
        parts, b = english(satoshi, white, green)
        en_h = EN_BOTTOM - EN_TOP
        en_w = (b[2] - b[0]) * en_h / (b[3] - b[1])
        en = place(parts, b, TEXT_X, EN_TOP, height=en_h)
        ap, ab = arabic(ghorab, white, en_w, AR_BOTTOM - AR_TOP)
        ar = place(ap, ab, TEXT_X, AR_TOP, width=en_w, height=AR_BOTTOM - AR_TOP)
        return icon(white, green) + en + ar

    def stacked(white, green):
        parts, b = english(satoshi, white, green)
        en_h = EN_BOTTOM - EN_TOP
        w = (b[2] - b[0]) * en_h / (b[3] - b[1])
        k = 0.93
        ix = (w - ICON_W * k) / 2
        top = ICON_H * k + 82
        en = place(parts, b, 0, top, height=en_h)
        ap, ab = arabic(ghorab, white, w, AR_BOTTOM - AR_TOP)
        ar = place(ap, ab, 0, top + AR_TOP - EN_TOP, width=w, height=AR_BOTTOM - AR_TOP)
        return icon(white, green, ix, 0, k) + en + ar, w, top + AR_BOTTOM - EN_TOP

    def english_only(white, green, frame):
        parts, b = english(satoshi, white, green)
        box, pad = 300, 48
        k = (box - 2 * pad) / ICON_H
        tile = (f'<rect x="6" y="6" width="{box - 12}" height="{box - 12}" rx="66" fill="none" stroke="{frame}" stroke-width="12"/>'
                + icon(white, green, (box - ICON_W * k) / 2, pad, k))
        en_h = 150
        w = (b[2] - b[0]) * en_h / (b[3] - b[1])
        return tile + place(parts, b, box + 56, (box - en_h) / 2, height=en_h), box + 56 + w, box

    def one_line(white, green):
        """Icon and TharwaFX on one line, for tight spaces such as the client sidebar."""
        parts, b = english(satoshi, white, green)
        en_h, k = 150, 0.62
        h = ICON_H * k
        w = (b[2] - b[0]) * en_h / (b[3] - b[1])
        x = ICON_W * k + 46
        return icon(white, green, 0, 0, k) + place(parts, b, x, h - en_h - 4, height=en_h), x + w, h

    def tile(white, green, frame):
        """The header logo: the icon in a rounded green-framed tile, then TharwaFX. Proportions measured on the
        brand's tile lockup: frame 2% of the tile, corner 22%, icon 75.5% of the tile height, words 57.5% tall,
        starting 21.5% down and 23% of a tile after it."""
        parts, b = english(satoshi, white, green)
        box = 300
        k = box * .755 / ICON_H
        art = (f'<rect x="3" y="3" width="{box - 6}" height="{box - 6}" rx="63" fill="none" stroke="{frame}" stroke-width="6"/>'
               + icon(white, green, (box - ICON_W * k) / 2, (box - ICON_H * k) / 2, k))
        en_h, x = box * .575, box * 1.23
        w = (b[2] - b[0]) * en_h / (b[3] - b[1])
        return art + place(parts, b, x, box * .215, height=en_h), x + w, box

    pad = 4
    dark = lockup(WHITE, GREEN)
    full_w = TEXT_X + en_w
    files = {
        "logo.svg": svg(full_w + 2 * pad, ICON_H + 2 * pad + 2, dark, -pad, EN_TOP - pad),
        "logo-light.svg": svg(full_w + 2 * pad, ICON_H + 2 * pad + 2, lockup(INK, DEEP), -pad, EN_TOP - pad),
        "icon.svg": svg(ICON_W + 2 * pad, ICON_H + 2 * pad, icon(WHITE, GREEN), -pad, -pad),
        "icon-light.svg": svg(ICON_W + 2 * pad, ICON_H + 2 * pad, icon(INK, DEEP), -pad, -pad),
        "favicon.svg": svg(512, 512, f'<rect width="512" height="512" rx="112" fill="{INK}"/>'
                                      + icon(WHITE, GREEN, (512 - ICON_W * 0.95) / 2, (512 - ICON_H * 0.95) / 2, 0.95)),
    }
    body, w, h = stacked(WHITE, GREEN)
    files["logo-stacked.svg"] = svg(w + 2 * pad, h + 2 * pad, body, -pad, -pad)
    body, w, h = stacked(INK, DEEP)
    files["logo-stacked-light.svg"] = svg(w + 2 * pad, h + 2 * pad, body, -pad, -pad)
    body, w, h = english_only(WHITE, GREEN, GREEN)
    files["logo-en.svg"] = svg(w + 2 * pad, h + 2 * pad, body, -pad, -pad)
    body, w, h = tile(WHITE, GREEN, GREEN)
    files["logo-tile.svg"] = svg(w + 2 * pad, h + 2 * pad, body, -pad, -pad)
    body, w, h = one_line(WHITE, GREEN)
    files["logo-line.svg"] = svg(w + 2 * pad, h + 2 * pad, body, -pad, -pad)
    for name, data in files.items():
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(data)
        print(f"{name:24} {len(data) // 1024} KB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
