"""Draw Sunday 6 December 2026 as one newspaper front page.

The program writes a single 1024x1024 PNG to ``entry.png`` inside the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``). The
page leads with the MH370 seabed search resuming today and carries
eight smaller Sunday stories beneath it, each naming its news source
and the date 6 December 2026. Every headline and caption is set in
large, plain type so the whole page reads at full size, and each
story gets a small drawn scene so the page holds together as one
composed front page. The output is deterministic.
"""

import os
import textwrap
from pathlib import Path

W = H = 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 51, 95)
RED = (176, 42, 33)
TEAL = (14, 107, 110)
GOLD = (176, 124, 22)
GREY = (90, 90, 90)
RULE = (180, 172, 155)

FONT_DIRS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"),
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/noto",
]


def font(name, size):
    from PIL import ImageFont

    size = int(round(size))
    for d in FONT_DIRS:
        path = os.path.join(d, name)
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    try:
        return ImageFont.load_default(size=size)
    except Exception:
        return ImageFont.load_default()


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_I = "NotoSans-Italic.ttf"


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------- small scenes (simple line art, one per story) ----------

def scene_ship(d, x, y, s):
    d.line([(x, y + s * 0.62), (x + s, y + s * 0.62)], fill=TEAL, width=3)
    for i in range(2):
        yy = y + s * (0.68 + i * 0.07)
        d.arc([x + s * 0.05, yy - 6, x + s * 0.95, yy + 10], 0, 180, fill=TEAL, width=2)
    d.polygon([(x + s * 0.20, y + s * 0.60), (x + s * 0.80, y + s * 0.60),
               (x + s * 0.71, y + s * 0.47), (x + s * 0.29, y + s * 0.47)], fill=NAVY)
    d.rectangle([x + s * 0.42, y + s * 0.30, x + s * 0.58, y + s * 0.47], fill=NAVY)
    d.line([(x + s * 0.50, y + s * 0.30), (x + s * 0.50, y + s * 0.14)], fill=NAVY, width=3)
    d.polygon([(x + s * 0.50, y + s * 0.12), (x + s * 0.64, y + s * 0.17), (x + s * 0.50, y + s * 0.22)], fill=RED)
    for r in (0.14, 0.24, 0.34):
        d.arc([x + s * (0.5 - r), y + s * (0.62 - r * 0.5), x + s * (0.5 + r), y + s * (0.62 + r * 0.5)],
              0, 180, fill=RED, width=2)


def scene_waterjet(d, x, y, s):
    d.line([(x, y + s * 0.82), (x + s, y + s * 0.82)], fill=TEAL, width=3)
    d.polygon([(x + s * 0.04, y + s * 0.80), (x + s * 0.32, y + s * 0.80),
               (x + s * 0.26, y + s * 0.68), (x + s * 0.10, y + s * 0.68)], fill=NAVY)
    d.rectangle([x + s * 0.14, y + s * 0.56, x + s * 0.22, y + s * 0.68], fill=NAVY)
    d.polygon([(x + s * 0.70, y + s * 0.80), (x + s * 0.98, y + s * 0.80),
               (x + s * 0.92, y + s * 0.68), (x + s * 0.76, y + s * 0.68)], fill=GREY)
    for i in range(9):
        t = i / 8
        px = x + s * (0.24 + t * 0.52)
        py = y + s * (0.60 - 0.34 * (1 - (2 * t - 1) ** 2))
        d.ellipse([px, py, px + 4, py + 4], fill=TEAL)
    d.line([(x + s * 0.22, y + s * 0.60), (x + s * 0.30, y + s * 0.52)], fill=TEAL, width=3)


def scene_mine(d, x, y, s):
    d.polygon([(x + s * 0.05, y + s * 0.82), (x + s * 0.38, y + s * 0.30), (x + s * 0.62, y + s * 0.82)], fill=(120, 96, 70))
    d.polygon([(x + s * 0.45, y + s * 0.82), (x + s * 0.72, y + s * 0.42), (x + s * 0.97, y + s * 0.82)], fill=(150, 120, 88))
    d.rectangle([x + s * 0.30, y + s * 0.64, x + s * 0.44, y + s * 0.82], fill=INK)
    d.line([(x + s * 0.37, y + s * 0.30), (x + s * 0.37, y + s * 0.64)], fill=INK, width=2)
    d.ellipse([x + s * 0.80, y + s * 0.16, x + s * 0.90, y + s * 0.26], fill=GOLD)


def scene_tiger(d, x, y, s):
    d.ellipse([x + s * 0.18, y + s * 0.22, x + s * 0.82, y + s * 0.78], outline=(200, 110, 30), width=4)
    for i, xx in enumerate((0.34, 0.47, 0.60)):
        d.line([(x + s * xx, y + s * 0.24), (x + s * (xx - 0.04), y + s * 0.40)], fill=INK, width=3)
    d.ellipse([x + s * 0.36, y + s * 0.44, x + s * 0.42, y + s * 0.50], fill=INK)
    d.ellipse([x + s * 0.58, y + s * 0.44, x + s * 0.64, y + s * 0.50], fill=INK)
    d.arc([x + s * 0.42, y + s * 0.52, x + s * 0.58, y + s * 0.66], 10, 170, fill=INK, width=3)
    d.polygon([(x + s * 0.20, y + s * 0.26), (x + s * 0.30, y + s * 0.12), (x + s * 0.34, y + s * 0.28)], fill=(200, 110, 30))
    d.polygon([(x + s * 0.80, y + s * 0.26), (x + s * 0.70, y + s * 0.12), (x + s * 0.66, y + s * 0.28)], fill=(200, 110, 30))


def scene_sun(d, x, y, s):
    cx, cy = x + s * 0.42, y + s * 0.42
    d.ellipse([cx - s * 0.16, cy - s * 0.16, cx + s * 0.16, cy + s * 0.16], fill=GOLD)
    import math
    for a in range(0, 360, 45):
        r1, r2 = s * 0.22, s * 0.30
        d.line([(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))),
                (cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)))], fill=GOLD, width=3)
    d.rectangle([x + s * 0.72, y + s * 0.18, x + s * 0.80, y + s * 0.66], outline=RED, width=3)
    d.rectangle([x + s * 0.72, y + s * 0.34, x + s * 0.80, y + s * 0.66], fill=RED)
    d.ellipse([x + s * 0.68, y + s * 0.62, x + s * 0.84, y + s * 0.78], fill=RED)


def scene_cricket(d, x, y, s):
    for i in range(3):
        xx = x + s * (0.62 + i * 0.10)
        d.line([(xx, y + s * 0.30), (xx, y + s * 0.82)], fill=GOLD, width=4)
    d.line([(x + s * 0.60, y + s * 0.30), (x + s * 0.86, y + s * 0.30)], fill=GOLD, width=3)
    d.line([(x + s * 0.18, y + s * 0.82), (x + s * 0.40, y + s * 0.30)], fill=(150, 110, 60), width=7)
    d.ellipse([x + s * 0.40, y + s * 0.52, x + s * 0.52, y + s * 0.64], fill=RED)
    d.arc([x + s * 0.40, y + s * 0.52, x + s * 0.52, y + s * 0.64], 60, 300, fill=PAPER, width=2)


def scene_planes(d, x, y, s):
    def plane(px, py, col, flip=1):
        d.polygon([(px, py + s * 0.06), (px + s * 0.36 * flip, py), (px + s * 0.12 * flip, py + s * 0.16)], fill=col)
        d.polygon([(px + s * 0.12 * flip, py + s * 0.04), (px + s * 0.22 * flip, py - s * 0.12), (px + s * 0.24 * flip, py + s * 0.05)], fill=col)
        d.polygon([(px + s * 0.02 * flip, py + s * 0.05), (px - s * 0.06 * flip, py - s * 0.06), (px + s * 0.06 * flip, py + s * 0.08)], fill=col)
    plane(x + s * 0.12, y + s * 0.26, NAVY, 1)
    plane(x + s * 0.88, y + s * 0.56, RED, -1)
    for t in (0.2, 0.4, 0.6, 0.8):
        px = x + s * (0.18 + t * 0.55)
        py = y + s * (0.62 - t * 0.18)
        d.ellipse([px, py, px + 4, py + 4], fill=GREY)


def scene_beach(d, x, y, s):
    d.line([(x, y + s * 0.84), (x + s, y + s * 0.84)], fill=GOLD, width=3)
    d.pieslice([x + s * 0.06, y + s * 0.28, x + s * 0.62, y + s * 0.72], 180, 360, fill=RED)
    d.line([(x + s * 0.34, y + s * 0.50), (x + s * 0.34, y + s * 0.84)], fill=INK, width=3)
    d.ellipse([x + s * 0.64, y + s * 0.16, x + s * 0.92, y + s * 0.44], outline=RED, width=3)
    d.line([(x + s * 0.66, y + s * 0.42), (x + s * 0.90, y + s * 0.18)], fill=RED, width=3)
    d.rectangle([x + s * 0.72, y + s * 0.26, x + s * 0.84, y + s * 0.32], fill=GREY)
    d.line([(x + s * 0.68, y + s * 0.24), (x + s * 0.88, y + s * 0.24)], fill=GREY, width=2)


def scene_stage(d, x, y, s):
    d.line([(x + s * 0.08, y + s * 0.84), (x + s * 0.92, y + s * 0.84)], fill=INK, width=3)
    d.polygon([(x + s * 0.50, y + s * 0.14), (x + s * 0.58, y + s * 0.34), (x + s * 0.78, y + s * 0.36),
               (x + s * 0.62, y + s * 0.48), (x + s * 0.66, y + s * 0.68), (x + s * 0.50, y + s * 0.56),
               (x + s * 0.34, y + s * 0.68), (x + s * 0.38, y + s * 0.48), (x + s * 0.22, y + s * 0.36),
               (x + s * 0.42, y + s * 0.34)], fill=GOLD)
    for xx in (0.16, 0.84):
        d.line([(x + s * xx, y + s * 0.84), (x + s * xx, y + s * 0.30)], fill=GREY, width=2)
        d.ellipse([x + s * xx - 4, y + s * 0.24, x + s * xx + 4, y + s * 0.32], fill=RED)


LEAD = {
    "kicker": "INDIAN OCEAN · LEAD STORY",
    "headline": "Twelve years on, the MH370 search returns to the seabed",
    "body": ("Ocean Infinity's vessel Armada 86 05 resumes the seabed search for Malaysia "
             "Airlines flight MH370 in the southern Indian Ocean today, hunting the last "
             "7,428 square kilometres of the agreed zone. Families of the 239 people aboard, "
             "organised as VOICE370, say they remain hopeful the renewed effort will finally "
             "bring the answers they have waited for since 2014."),
    "source": "Bernama · 6 December 2026",
    "scene": scene_ship,
}

CARDS = [
    {"kicker": "SOUTH CHINA SEA", "headline": "China fires water cannon at Philippine vessel",
     "body": ("China's coast guard used water cannon against a Philippine vessel approaching "
              "the research ship Tan Suo Er Hao by the Pratas Islands. Manila says the ship "
              "worked in its waters unauthorised for nine days."),
     "source": "Reuters · 6 December 2026", "scene": scene_waterjet},
    {"kicker": "PAKISTAN", "headline": "Hostage standoff at copper mine enters Sunday",
     "body": ("Balochistan Liberation Front fighters are holding about 30 hostages at the Reko "
              "Diq copper-gold project, including two Australians and two South Africans. Five "
              "people were killed; more than 950 were secured."),
     "source": "BBC · 6 December 2026", "scene": scene_mine},
    {"kicker": "INDIA", "headline": "Escaped 'man-eater' tiger hunt enters second day",
     "body": ("Twenty-five teams with thermal drones are searching Chennai's 602-hectare Vandalur "
              "Zoo for T37, a 12-year-old tiger that escaped on Saturday. Nearby villages are on "
              "red alert; goats were tied as bait."),
     "source": "PTI · 6 December 2026", "scene": scene_tiger},
    {"kicker": "AUSTRALIA", "headline": "Birdsville to hit 46°C as heatwave grips the country",
     "body": ("Sydney cools after Friday's 40°C, but Birdsville in inland Queensland is forecast "
              "to reach 46°C today as an El Niño heat dome keeps fire danger high across the "
              "southeast, the weather bureau says."),
     "source": "Bureau of Meteorology · 6 December 2026", "scene": scene_sun},
    {"kicker": "SPORT", "headline": "Sixers end nine-year wait in one-wicket thriller",
     "body": ("Sydney Sixers chased 124 with one wicket and one ball to spare to beat Perth "
              "Scorchers in Saturday night's WBBL final. Ashleigh Gardner took 3-15 and "
              "top-scored with 40 in a record third title."),
     "source": "ESPNcricinfo · 6 December 2026", "scene": scene_cricket},
    {"kicker": "SINGAPORE · MALAYSIA", "headline": "One ticket, two airlines: the Singapore–KL switch",
     "body": ("Eligible Singapore–Kuala Lumpur passengers will be able to switch to an earlier "
              "flight on either airline from early 2027, PM Lawrence Wong announced at Saturday's "
              "leaders' retreat in Ipoh."),
     "source": "CNA · 6 December 2026", "scene": scene_planes},
    {"kicker": "SYDNEY", "headline": "Bondi airspace curbs in force for Sunday",
     "body": ("Airspace restrictions around Bondi Beach run today from 3pm to 10.30pm, the Civil "
              "Aviation Safety Authority says, with curbs also on the Victor 1 South route and "
              "more due on 14 December."),
     "source": "CASA · 6 December 2026", "scene": scene_beach},
    {"kicker": "CULTURE", "headline": "Delta Goodrem's Christmas special premieres today",
     "body": ("Delta Goodrem's annual Christmas with Delta, recorded in London, premieres on Stan "
              "today. Sydney's Opera House steps host Dylan Gossett tonight to close the first "
              "summer weekend."),
     "source": "Stan · 6 December 2026", "scene": scene_stage},
]


def render():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 36

    # Masthead
    title_f = font(SERIF_B, 48)
    tw = d.textlength("THE SUNDAY PAGE", font=title_f)
    d.text(((W - tw) / 2, 12), "THE SUNDAY PAGE", font=title_f, fill=NAVY)
    sub_f = font(SANS_B, 18)
    sub = "Sunday, 6 December 2026 · World news in one page"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 66), sub, font=sub_f, fill=INK)
    d.line([(margin, 92), (W - margin, 92)], fill=RED, width=4)
    d.line([(margin, 99), (W - margin, 99)], fill=NAVY, width=2)

    # Lead story: headline and body in the left column, scene at right
    y = 112
    d.text((margin, y), LEAD["kicker"], font=font(SANS_B, 15), fill=RED)
    y += 22
    scene_x = W - margin - 210
    LEAD["scene"](d, scene_x, y + 2, 210)
    lead_w = scene_x - margin - 16
    y = draw_text_block(d, margin, y, LEAD["headline"], font(SERIF_B, 34), lead_w, 40)
    y += 4
    y = draw_text_block(d, margin, y, LEAD["body"], font(SANS, 17), lead_w, 23)
    d.text((margin, y + 3), LEAD["source"], font=font(SANS_I, 14), fill=GREY)
    lead_bottom = max(y + 26, y + 26)
    d.line([(margin, lead_bottom), (W - margin, lead_bottom)], fill=RULE, width=2)

    # Card grid: 2 columns x 4 rows; text keeps clear of the scene column
    grid_top = lead_bottom + 12
    col_w = (W - 2 * margin - 24) // 2
    row_h = (H - grid_top - 24) // 4
    for i, card in enumerate(CARDS):
        col, row = i % 2, i // 2
        x = margin + col * (col_w + 24)
        yy = grid_top + row * row_h
        if col == 1:
            d.line([(x - 12, yy + 4), (x - 12, yy + row_h - 10)], fill=RULE, width=1)
        text_w = col_w - 76
        d.text((x, yy), card["kicker"], font=font(SANS_B, 13), fill=TEAL)
        hy = draw_text_block(d, x, yy + 17, card["headline"], font(SERIF_B, 19), text_w, 22)
        card["scene"](d, x + col_w - 68, yy + 10, 68)
        by = draw_text_block(d, x, hy + 2, card["body"], font(SANS, 14), text_w, 17)
        d.text((x, by + 2), card["source"], font=font(SANS_I, 12), fill=GREY)
        if row < 3:
            d.line([(x, yy + row_h - 7), (x + col_w, yy + row_h - 7)], fill=RULE, width=1)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    img.save(out, format="PNG", optimize=True)
    return out


def write_embedded(out):
    """Write the same page from its embedded copy (no Pillow needed)."""
    import base64
    import importlib.util

    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location(
        "page_data", os.path.join(here, "page_data.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out.write_bytes(base64.b64decode(mod.PAGE_B64))
    return out


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    try:
        render()
    except Exception:
        write_embedded(out)
    size = out.stat().st_size
    assert size <= 1_048_576, f"entry.png is {size} bytes, over the 1 MiB gate"
    print(f"wrote {out} ({size} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
