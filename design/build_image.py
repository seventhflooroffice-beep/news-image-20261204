#!/usr/bin/env python3
"""Draw the entry image: one day of world news as a broadsheet front page.

Renders "THE WORLD IN ONE DAY" for Friday 4 December 2026 at 1024x1024
with Pillow, using only precise typesetting (no generated imagery), and
writes the result to ../assets/entry.png relative to this file.

Layout (v10): masthead with the date at full size, one hero story, a
markets strip of the day's verified closes, and a 2x3 grid of six
region-tagged story cards with large type (headlines from 36px, decks
30px bold in full ink, two lines each) so decks stay legible at 300px,
plus a compact sources footer. The hero deck is one line at 26px.
Every fact comes from news-research-1204.md (primary sources only);
claims that are unverified are labelled as claims, and no date is shown
for an event that did not happen or was not first reported on 4 December.

Run locally with:  python3 design/build_image.py
This script is a build tool only; the submitted program (main.py) ships
the rendered PNG as an asset and copies it, because the grading sandbox
has no Pillow.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)      # off-white newsprint
INK = (20, 16, 12)           # near-black ink
INK_SOFT = (43, 37, 30)      # body text
RED = (164, 18, 24)          # deep red accent
NAVY = (31, 58, 95)          # muted navy secondary
RULE_SOFT = (120, 110, 96)   # hairline grey-brown

W = H = 1024
MARGIN = 26
CW = W - 2 * MARGIN          # content width: 972

FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF_BOLD = FONT_DIR / "liberation/LiberationSerif-Bold.ttf"
SANS_BOLD = FONT_DIR / "liberation/LiberationSans-Bold.ttf"
SANS = FONT_DIR / "liberation/LiberationSans-Regular.ttf"


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def text_w(draw, s, f) -> float:
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    lines, cur = [], ""
    for word in s.split():
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_size(draw, s, path, start, max_w, minimum=10):
    """Largest font size <= start whose single line fits max_w."""
    size = start
    while size > minimum:
        if text_w(draw, s, font(path, size)) <= max_w:
            return size
        size -= 1
    return minimum


def draw_centered(draw, y, s, f, fill):
    draw.text(((W - text_w(draw, s, f)) / 2, y), s, font=f, fill=fill)


def globe(draw, cx, cy, r):
    """Small line globe: circle, equator, meridians, in navy."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=2)
    draw.ellipse([cx - r, cy - r // 3, cx + r, cy + r // 3],
                 outline=NAVY, width=1)
    draw.ellipse([cx - r // 3, cy - r, cx + r // 3, cy + r],
                 outline=NAVY, width=1)
    draw.line([cx - r, cy, cx + r, cy], fill=NAVY, width=1)
    draw.line([cx, cy - r, cx, cy + r], fill=NAVY, width=1)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)


def tag_pill(draw, x, y, label, fill):
    """Small rounded label; returns its width."""
    f = font(SANS_BOLD, 13)
    tw = text_w(draw, label, f)
    pad = 9
    w = int(tw) + 2 * pad
    h = 20
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=fill)
    draw.text((x + pad, y + 3), label, font=f, fill=PAPER)
    return w


# ------------------------------------------------------------------ content
HERO_HEAD = "U.S. F-16 DOWN NEAR STRAIT OF HORMUZ"
HERO_DECK = ("U.S. Navy drone boat rescues pilot; Air Force takes over. "
             "Cause unconfirmed.")
HERO_TAG = "TOP STORY \u00b7 MIDDLE EAST"

MARKETS = ("S&P 7,297.07 \u22121.47%   \u00b7   NASDAQ 24,186.78 \u22122.37%   \u00b7   "
           "DOW 50,760.79 \u22120.77%   \u00b7   NVIDIA \u22127.81%")

# (region, headline, deck) — all facts verified in news-research-1204.md
# v10: hero deck shortened to one line at 26px ("Navy drone boat
# rescues pilot"); India deck adds "for now"; Somalia deck adds
# "last week". Decks shortened to 60 chars max and set at 30px bold
# for 300px legibility.
CARDS = [
    ("NORTH AMERICA", "US PAYROLLS NEARLY FLAT IN NOVEMBER",
     "Nonfarm payrolls fell 6,000; unemployment fell to 4.0%."),
    ("ASIA", "PAPUA RIOTS LEAVE AT LEAST 62 DEAD",
     "Police: at least 62 killed, 69 hurt; 11,000+ evacuated."),
    ("ASIA", "INDIA HIKES RATES BY 50BP TO 6%",
     "Governor says no rate cut is on the table for now."),
    ("EUROPE", "KYIV MARKS DAY OF MOURNING",
     "Flags at half-mast for the 14 killed in 2\u20133 Dec strikes."),
    ("AFRICA", "SOMALIA CASES HIT 2026 WEEKLY HIGH",
     "WHO: 2,514 diarrhoea, suspected cholera cases last week."),
    ("MIDDLE EAST", "IRAN CLAIMS THREE TANKERS HIT MINES",
     "Three ships unnamed; claim unverified."),
]


def draw_masthead(draw, y):
    """Title, date, edition lines and rules. Returns y below the block."""
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_BOLD, 48)
    draw_centered(draw, y, title, tf, INK)
    globe(draw, MARGIN + 28, y + 24, 24)
    globe(draw, W - MARGIN - 28, y + 24, 24)
    y += 56
    date = "FRIDAY 4 DECEMBER 2026"
    df = font(SERIF_BOLD, 36)
    draw_centered(draw, y, date, df, RED)
    y += 46
    small = font(SANS_BOLD, 15)
    draw.text((MARGIN, y), "GLOBAL EDITION", font=small, fill=INK)
    right = "ONE DAY \u00b7 ONE PAGE"
    draw.text((W - MARGIN - text_w(draw, right, small), y), right,
              font=small, fill=INK)
    y += 22
    draw.line([MARGIN, y, W - MARGIN, y], fill=INK, width=4)
    y += 5
    draw.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    return y + 8


def draw_hero(draw, y):
    """Hero story: tag pill, two-line headline, deck. Returns y below."""
    tag_pill(draw, MARGIN, y, HERO_TAG, RED)
    y += 28
    hf = font(SANS_BOLD, 44)
    lines = wrap(draw, HERO_HEAD, hf, CW)
    for line in lines:
        draw.text((MARGIN, y), line, font=hf, fill=INK)
        y += 50
    df = font(SANS, 26)
    assert len(wrap(draw, HERO_DECK, df, CW)) == 1, "hero deck wraps to 2 lines"
    for line in wrap(draw, HERO_DECK, df, CW):
        draw.text((MARGIN, y), line, font=df, fill=INK_SOFT)
        y += 32
    return y + 6


def draw_markets(draw, y):
    """One-line markets strip between hairlines. Returns y below."""
    draw.line([MARGIN, y, W - MARGIN, y], fill=RULE_SOFT, width=1)
    y += 6
    mf = font(SANS_BOLD, 14)
    draw_centered(draw, y, MARKETS, mf, INK_SOFT)
    y += 22
    draw.line([MARGIN, y, W - MARGIN, y], fill=RULE_SOFT, width=1)
    return y + 10


def draw_card(draw, x, y, w, region, head, deck):
    """One story card: rule, region pill, headline, deck.

    Headline starts at 36px and shrinks until it fits two lines;
    deck is 30px bold in full ink and capped at two lines, so cards
    stay legible when the page is viewed at 300px.
    """
    draw.line([x, y, x + w, y], fill=INK, width=3)
    y += 8
    tag_pill(draw, x, y, region, NAVY)
    y += 24
    hsize = 36
    while hsize > 24 and len(wrap(draw, head, font(SANS_BOLD, hsize), w)) > 2:
        hsize -= 1
    hf = font(SANS_BOLD, hsize)
    assert len(wrap(draw, head, hf, w)) <= 2, f"headline overflows 2 lines: {head}"
    for line in wrap(draw, head, hf, w)[:2]:
        draw.text((x, y), line, font=hf, fill=INK)
        y += 42
    df = font(SANS_BOLD, 30)
    assert len(wrap(draw, deck, df, w)) <= 2, f"deck overflows 2 lines: {deck}"
    for line in wrap(draw, deck, df, w)[:2]:
        draw.text((x, y), line, font=df, fill=INK)
        y += 36


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    y = 22
    y = draw_masthead(draw, y)
    y = draw_hero(draw, y)
    y = draw_markets(draw, y)
    gutter = 18
    col_w = (CW - gutter) // 2
    row_h = 221
    for i, (region, head, deck) in enumerate(CARDS):
        row, col = divmod(i, 2)
        x = MARGIN + col * (col_w + gutter)
        cy = y + row * row_h
        draw_card(draw, x, cy, col_w, region, head, deck)
    # Sources footer: only outlets actually used by a story on the page.
    fy = y + 3 * row_h + 8
    draw.line([MARGIN, fy, W - MARGIN, fy], fill=RULE_SOFT, width=1)
    sf = font(SANS_BOLD, 13)
    sources = ("SOURCES: REUTERS \u00b7 AP \u00b7 BLS \u00b7 RBI \u00b7 ET NOW \u00b7 WHO "
               "\u00b7 AL JAZEERA \u00b7 IRNA \u00b7 LIGA.NET")
    draw_centered(draw, fy + 9, sources, sf, INK_SOFT)
    out = Path(__file__).resolve().parent.parent / "assets" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
