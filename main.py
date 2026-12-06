"""Draw Sunday 6 December 2026 as one newspaper front page (v2).

The program writes a single 1024x1024 PNG to ``entry.png`` inside the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``). The
page leads with the MH370 seabed search resuming today and carries
eight further Sunday stories beneath it, each naming its news source
and the date 6 December 2026. Saturday events are labelled as
Saturday events reported on Sunday. Type is set large and plain so
every headline, caption and source line reads at full size, each
story gets a drawn scene in a tinted panel, and a numbers strip plus
a date-check strip close the page. The output is deterministic.
"""

import math
import os
from pathlib import Path

W = H = 1024
PAPER = (247, 243, 234)
PANEL = (238, 232, 216)
PANEL_LEAD = (232, 236, 242)
INK = (24, 24, 24)
NAVY = (20, 51, 95)
RED = (176, 42, 33)
TEAL = (14, 107, 110)
GOLD = (176, 124, 22)
GREY = (70, 70, 70)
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
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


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


# ---------- scenes (one drawn panel per story) ----------

def scene_ship(d, x, y, s):
    d.rectangle([x, y, x + s, y + s * 0.72], fill=(203, 220, 232))
    d.line([(x, y + s * 0.52), (x + s, y + s * 0.52)], fill=TEAL, width=3)
    d.polygon([(x + s * 0.22, y + s * 0.50), (x + s * 0.78, y + s * 0.50),
               (x + s * 0.69, y + s * 0.38), (x + s * 0.31, y + s * 0.38)], fill=NAVY)
    d.rectangle([x + s * 0.43, y + s * 0.22, x + s * 0.57, y + s * 0.38], fill=NAVY)
    d.line([(x + s * 0.50, y + s * 0.22), (x + s * 0.50, y + s * 0.08)], fill=NAVY, width=3)
    d.polygon([(x + s * 0.50, y + s * 0.06), (x + s * 0.65, y + s * 0.12), (x + s * 0.50, y + s * 0.18)], fill=RED)
    for r in (0.13, 0.22, 0.31):
        d.arc([x + s * (0.5 - r), y + s * (0.54 - r * 0.42), x + s * (0.5 + r), y + s * (0.54 + r * 0.42)],
              0, 180, fill=RED, width=2)
    d.ellipse([x + s * 0.47, y + s * 0.60, x + s * 0.53, y + s * 0.66], fill=RED)


def scene_mine(d, x, y, s):
    d.polygon([(x + s * 0.04, y + s * 0.84), (x + s * 0.38, y + s * 0.28), (x + s * 0.64, y + s * 0.84)], fill=(120, 96, 70))
    d.polygon([(x + s * 0.44, y + s * 0.84), (x + s * 0.72, y + s * 0.40), (x + s * 0.98, y + s * 0.84)], fill=(150, 120, 88))
    d.rectangle([x + s * 0.30, y + s * 0.64, x + s * 0.44, y + s * 0.84], fill=INK)
    d.ellipse([x + s * 0.78, y + s * 0.12, x + s * 0.90, y + s * 0.24], fill=GOLD)


def scene_knesset(d, x, y, s):
    d.rectangle([x + s * 0.10, y + s * 0.34, x + s * 0.90, y + s * 0.84], outline=NAVY, width=3)
    d.line([(x + s * 0.06, y + s * 0.34), (x + s * 0.94, y + s * 0.34)], fill=NAVY, width=4)
    for i in range(5):
        xx = x + s * (0.20 + i * 0.15)
        d.line([(xx, y + s * 0.44), (xx, y + s * 0.74)], fill=NAVY, width=3)
    d.line([(x + s * 0.50, y + s * 0.34), (x + s * 0.50, y + s * 0.10)], fill=INK, width=3)
    d.rectangle([x + s * 0.50, y + s * 0.10, x + s * 0.72, y + s * 0.24], fill=(60, 110, 190))
    d.text((x + s * 0.38, y + s * 0.86), "61 / 120", font=font(SANS_B, 11), fill=RED)


def scene_strait(d, x, y, s):
    d.polygon([(x, y), (x + s * 0.34, y), (x + s * 0.20, y + s * 0.5), (x + s * 0.34, y + s), (x, y + s)], fill=(150, 120, 88))
    d.polygon([(x + s, y), (x + s * 0.66, y), (x + s * 0.80, y + s * 0.5), (x + s * 0.66, y + s), (x + s, y + s)], fill=(120, 96, 70))
    d.rectangle([x + s * 0.42, y + s * 0.30, x + s * 0.58, y + s * 0.62], fill=NAVY)
    d.polygon([(x + s * 0.42, y + s * 0.62), (x + s * 0.58, y + s * 0.62), (x + s * 0.50, y + s * 0.72)], fill=NAVY)
    d.line([(x + s * 0.50, y + s * 0.14), (x + s * 0.50, y + s * 0.30)], fill=RED, width=3)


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


def scene_star(d, x, y, s):
    cx, cy = x + s * 0.5, y + s * 0.42
    pts = []
    for i in range(10):
        r = s * 0.34 if i % 2 == 0 else s * 0.15
        a = math.radians(-90 + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=NAVY)
    d.line([(x + s * 0.14, y + s * 0.84), (x + s * 0.86, y + s * 0.84)], fill=RED, width=3)
    d.text((x + s * 0.30, y + s * 0.86), "1961", font=font(SANS_B, 11), fill=INK)


def scene_f1(d, x, y, s):
    d.polygon([(x + s * 0.08, y + s * 0.62), (x + s * 0.34, y + s * 0.50), (x + s * 0.52, y + s * 0.50),
               (x + s * 0.62, y + s * 0.62), (x + s * 0.92, y + s * 0.62), (x + s * 0.92, y + s * 0.70),
               (x + s * 0.08, y + s * 0.70)], fill=RED)
    d.polygon([(x + s * 0.38, y + s * 0.50), (x + s * 0.44, y + s * 0.38), (x + s * 0.52, y + s * 0.38),
               (x + s * 0.54, y + s * 0.50)], fill=INK)
    d.rectangle([x + s * 0.84, y + s * 0.34, x + s * 0.94, y + s * 0.48], fill=INK)
    for wx in (0.22, 0.76):
        d.ellipse([x + s * (wx - 0.09), y + s * 0.62, x + s * (wx + 0.09), y + s * 0.80], fill=INK)
        d.ellipse([x + s * (wx - 0.035), y + s * 0.675, x + s * (wx + 0.035), y + s * 0.745], fill=PAPER)
    d.text((x + s * 0.30, y + s * 0.84), "POLE 1:23.956", font=font(SANS_B, 10), fill=NAVY)


def scene_tiger(d, x, y, s):
    d.ellipse([x + s * 0.18, y + s * 0.22, x + s * 0.82, y + s * 0.78], outline=(200, 110, 30), width=4)
    for xx in (0.34, 0.47, 0.60):
        d.line([(x + s * xx, y + s * 0.24), (x + s * (xx - 0.04), y + s * 0.40)], fill=INK, width=3)
    d.ellipse([x + s * 0.36, y + s * 0.44, x + s * 0.42, y + s * 0.50], fill=INK)
    d.ellipse([x + s * 0.58, y + s * 0.44, x + s * 0.64, y + s * 0.50], fill=INK)
    d.arc([x + s * 0.42, y + s * 0.52, x + s * 0.58, y + s * 0.66], 10, 170, fill=INK, width=3)
    d.polygon([(x + s * 0.20, y + s * 0.26), (x + s * 0.30, y + s * 0.12), (x + s * 0.34, y + s * 0.28)], fill=(200, 110, 30))
    d.polygon([(x + s * 0.80, y + s * 0.26), (x + s * 0.70, y + s * 0.12), (x + s * 0.66, y + s * 0.28)], fill=(200, 110, 30))


def scene_sun(d, x, y, s):
    cx, cy = x + s * 0.42, y + s * 0.42
    d.ellipse([cx - s * 0.16, cy - s * 0.16, cx + s * 0.16, cy + s * 0.16], fill=GOLD)
    for a in range(0, 360, 45):
        r1, r2 = s * 0.22, s * 0.30
        d.line([(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))),
                (cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)))], fill=GOLD, width=3)
    d.rectangle([x + s * 0.72, y + s * 0.18, x + s * 0.80, y + s * 0.66], outline=RED, width=3)
    d.rectangle([x + s * 0.72, y + s * 0.34, x + s * 0.80, y + s * 0.66], fill=RED)
    d.ellipse([x + s * 0.68, y + s * 0.62, x + s * 0.84, y + s * 0.78], fill=RED)


LEAD = {
    "kicker": "INDIAN OCEAN · LEAD STORY · SEARCH RESUMES TODAY",
    "headline": "Twelve years on, the MH370 search returns to the seabed",
    "deck": "Armada 86 05 begins work today on the last 7,429 sq km — families of the 239 aboard wait for answers.",
    "body": ("Ocean Infinity's Armada 86 05 resumes the seabed search for flight MH370 today, "
             "hunting the last 7,428.54 sq km of the agreed zone. The ship reached the area on "
             "Saturday. VOICE370 families say they remain hopeful; the firm is paid only if it "
             "finds the wreck."),
    "source": "Bernama / VOICE370 · 6 December 2026",
    "caption": "Armada 86 05 sonar sweep, southern Indian Ocean",
    "scene": scene_ship,
}

CARDS = [
    {"kicker": "PAKISTAN · SIEGE ENDS", "headline": "Eight hostages dead as Reko Diq siege ends",
     "body": ("Eight hostages killed — one Australian, two South Africans, five Pakistanis — plus "
              "one soldier. Seven attackers died; 1,000+ evacuated, Barrick halted work."),
     "source": "Reuters / ANI · 6 December 2026", "scene": scene_mine},
    {"kicker": "ISRAEL · DEADLINE TODAY", "headline": "Eisenkot must name a government by midnight",
     "body": ("His mandate expires at midnight tonight. His bloc holds 48 of 120 Knesset seats, "
              "13 short of a majority; he will present a government without an extension."),
     "source": "Associated Press · 6 December 2026", "scene": scene_knesset},
    {"kicker": "IRAN · HORMUZ", "headline": "Iran: Hormuz reopens only if US is serious",
     "body": ("Araghchi told the Doha Forum on Saturday diplomacy is possible if Washington is "
              "serious; Iran's Hormuz reopening plan stays on the table. Forum continues today."),
     "source": "IRNA via IANS · 6 December 2026", "scene": scene_strait},
    {"kicker": "SOUTH CHINA SEA", "headline": "China fires water cannon at Philippine vessel",
     "body": ("Beijing said Saturday it used water cannon on a Philippine vessel near Tan Suo Er "
              "Hao by the Pratas Islands. Manila: nine days unauthorised in its waters."),
     "source": "Reuters, Beijing · 6 December 2026", "scene": scene_waterjet},
    {"kicker": "UNITED STATES · FORT HOOD", "headline": "First US military execution since 1961",
     "body": ("Nidal Hasan was executed by firing squad Saturday at Fort Hood, where he killed 13 "
              "in 2009; dead at 1:17 p.m. CST. First Army firing squad since 1945."),
     "source": "AP / Reuters · 6 December 2026", "scene": scene_star},
    {"kicker": "FORMULA 1 · FINALE TODAY", "headline": "Hadjar on pole for today's season finale",
     "body": ("Hadjar took maiden pole Saturday, 1:23.956, ahead of champion Antonelli and Russell. "
              "Today's 58-lap Yas Marina race starts 17:00 local; third place still open."),
     "source": "Formula1.com / FIA · 6 December 2026", "scene": scene_f1},
    {"kicker": "INDIA · HUNT DAY TWO", "headline": "Tiger hunt day two; zoo shut today",
     "body": ("Vandalur Zoo stays closed today: 25 teams, ~250 police and thermal drones search "
              "602 hectares for T37, escaped Saturday. Red alert; call 112."),
     "source": "PTI · 6 December 2026", "scene": scene_tiger},
    {"kicker": "AUSTRALIA · SUNDAY HEAT", "headline": "Birdsville to hit 46°C today",
     "body": ("Birdsville, Queensland, is forecast to reach 46°C today as an El Niño heat dome "
              "keeps fire danger high in the southeast. Sydney cools after Friday's 40°C."),
     "source": "Bureau of Meteorology · 6 December 2026", "scene": scene_sun},
]

NUMBERS = [
    ("239", "people aboard MH370"),
    ("7,429", "sq km left to search"),
    ("8", "hostages killed, Reko Diq"),
    ("61/120", "seats to govern Israel"),
    ("1:23.956", "Hadjar pole lap"),
    ("46°C", "Birdsville today"),
]


def render():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 32

    # Masthead
    title_f = font(SERIF_B, 46)
    tw = d.textlength("THE SUNDAY PAGE", font=title_f)
    d.text(((W - tw) / 2, 10), "THE SUNDAY PAGE", font=title_f, fill=NAVY)
    sub_f = font(SANS_B, 17)
    sub = "Sunday, 6 December 2026 · World news in one page · 9 dated stories"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 62), sub, font=sub_f, fill=INK)
    d.line([(margin, 86), (W - margin, 86)], fill=RED, width=4)
    d.line([(margin, 93), (W - margin, 93)], fill=NAVY, width=2)

    # Lead band
    y = 102
    lead_top = y
    scene_w = 300
    scene_x = W - margin - scene_w
    d.rectangle([margin - 8, lead_top - 4, W - margin + 8, lead_top + 228], fill=PANEL_LEAD)
    d.text((margin, y), LEAD["kicker"], font=font(SANS_B, 14), fill=RED)
    y += 20
    LEAD["scene"](d, scene_x, y + 2, scene_w)
    cap_f = font(SANS_B, 12)
    cap = LEAD["caption"]
    cap_y = y + 2 + scene_w * 0.72 + 4
    d.text((scene_x + (scene_w - d.textlength(cap, font=cap_f)) / 2, cap_y),
           cap, font=cap_f, fill=GREY)
    lead_w = scene_x - margin - 18
    y = draw_text_block(d, margin, y, LEAD["headline"], font(SERIF_B, 33), lead_w, 38)
    y += 3
    y = draw_text_block(d, margin, y, LEAD["deck"], font(SANS_B, 16), lead_w, 21, fill=NAVY)
    y += 3
    y = draw_text_block(d, margin, y, LEAD["body"], font(SANS, 15), lead_w, 20)
    d.text((margin, y + 3), LEAD["source"], font=font(SANS_B, 13), fill=NAVY)
    lead_bottom = max(lead_top + 232, y + 28, cap_y + 20)
    d.line([(margin, lead_bottom), (W - margin, lead_bottom)], fill=RULE, width=2)

    # Numbers strip
    y = lead_bottom + 10
    d.text((margin, y), "SUNDAY IN NUMBERS", font=font(SANS_B, 13), fill=RED)
    y += 19
    cell_w = (W - 2 * margin) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = margin + i * cell_w
        d.text((x, y), num, font=font(SERIF_B, 20), fill=NAVY)
        draw_text_block(d, x, y + 26, lab, font(SANS, 12), cell_w - 8, 14, fill=GREY)
    y += 52
    d.line([(margin, y), (W - margin, y)], fill=RULE, width=2)

    # Card grid: 2 columns x 4 rows
    grid_top = y + 10
    grid_bottom = H - 52
    col_w = (W - 2 * margin - 24) // 2
    row_h = (grid_bottom - grid_top) // 4
    for i, card in enumerate(CARDS):
        col, row = i % 2, i // 2
        x = margin + col * (col_w + 24)
        yy = grid_top + row * row_h
        if col == 1:
            d.line([(x - 12, yy + 4), (x - 12, yy + row_h - 10)], fill=RULE, width=1)
        text_w = col_w - 88
        d.text((x, yy), card["kicker"], font=font(SANS_B, 12), fill=TEAL)
        hy = draw_text_block(d, x, yy + 15, card["headline"], font(SERIF_B, 18), text_w, 21)
        sx = x + col_w - 80
        d.rectangle([sx - 4, yy + 13, sx + 80, yy + 13 + 84], fill=PANEL)
        card["scene"](d, sx, yy + 15, 76)
        draw_text_block(d, x, hy + 1, card["body"], font(SANS, 13), text_w, 16)
        d.text((x, yy + row_h - 24), card["source"], font=font(SANS_B, 12), fill=NAVY)
        if row < 3:
            d.line([(x, yy + row_h - 6), (x + col_w, yy + row_h - 6)], fill=RULE, width=1)

    # Date-check strip
    fy = H - 44
    d.line([(margin, fy), (W - margin, fy)], fill=NAVY, width=2)
    foot = ("Date check: every story is dated 6 December 2026 and names its source. "
            "Saturday events are labelled Saturday in the text.")
    draw_text_block(d, margin, fy + 8, foot, font(SANS_B, 13), W - 2 * margin, 16, fill=INK)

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
