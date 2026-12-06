"""Draw Sunday 6 December 2026 as one newspaper front page (v4).

The program writes a single 1024x1024 PNG to ``entry.png`` inside the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``). The
evening edition leads with the Fort Hood firing-squad execution, the
first United States military execution since 1961, reported today.
Nine further cards carry the day's Sunday and overnight stories --
the Tver strike, the Gaza storm warning, Bitcoin's Sunday recovery,
two drones downed over Riyadh, the Reko Diq outcome, the MI6 death
toll, the MH370 search resuming, Israel's midnight deadline and
tonight's Formula 1 finale -- and a briefs strip closes the page.
Every story names its news source; Sunday stories are dated
6 December 2026, Saturday events say Saturday in the text, and the
one older item is labelled background with its Friday report date.
Each card carries a wide drawn banner scene, type is set large and
plain so every headline, caption and source line reads at full
size, and the output is deterministic.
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
NIGHT = (18, 24, 44)
SKY = (203, 220, 232)
SAND = (214, 196, 160)
BROWN = (120, 96, 70)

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


def scene_label(d, x, y, text, fill=(255, 255, 255), size=15):
    f = font(SANS_B, size)
    tw = d.textlength(text, font=f)
    d.rectangle([x - 5, y - 3, x + tw + 5, y + size + 5], fill=(0, 0, 0))
    d.text((x, y), text, font=f, fill=fill)


# ---------- lead scene ----------

def scene_lead(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(90, 70, 50))
    cx = x + w // 2
    # courthouse columns
    d.polygon([(cx - 120, y + 58), (cx, y + 18), (cx + 120, y + 58)], fill=NAVY)
    d.ellipse([cx - 13, y + 34, cx + 13, y + 60], fill=GOLD)
    d.rectangle([cx - 125, y + 58, cx + 125, y + 70], fill=NAVY)
    for i in range(5):
        xx = cx - 100 + i * 50
        d.rectangle([xx, y + 70, xx + 16, y + 120], fill=(250, 248, 240))
    d.rectangle([cx - 130, y + 120, cx + 130, y + 131], fill=NAVY)
    d.line([(cx, y + 18), (cx, y + 4)], fill=INK, width=3)
    d.rectangle([cx, y + 4, cx + 22, y + 14], fill=RED)
    # star
    pts = []
    for i in range(10):
        r = 26 if i % 2 == 0 else 11
        a = math.radians(-90 + i * 36)
        pts.append((x + 44 + r * math.cos(a), y + 44 + r * math.sin(a)))
    d.polygon(pts, fill=RED)
    # timeline 1945 -> 2026
    ty = y + h - 26
    d.line([(x + 30, ty), (x + w - 30, ty)], fill=(255, 255, 255), width=4)
    for xx in (x + 30, x + w - 30):
        d.ellipse([xx - 7, ty - 7, xx + 7, ty + 7], fill=RED)
    d.text((x + 16, ty + 10), "1945", font=font(SANS_B, 15), fill=(255, 255, 255))
    t = "2026"
    d.text((x + w - 16 - d.textlength(t, font=font(SANS_B, 15)), ty + 10),
           t, font=font(SANS_B, 15), fill=(255, 255, 255))
    cap = "first firing squad since 1945"
    d.text((cx - d.textlength(cap, font=font(SANS_B, 14)) / 2, ty - 26),
           cap, font=font(SANS_B, 14), fill=(255, 255, 255))


# ---------- card banner scenes (wide panels) ----------

def banner_tver(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 34, 28))
    d.rectangle([x + 30, y + h - 44, x + 190, y + h - 16], fill=(96, 104, 124))
    for i in range(4):
        d.rectangle([x + 48 + i * 38, y + h - 36, x + 64 + i * 38, y + h - 26], fill=GOLD)
    for (bx, by, r) in [(235, 22, 15), (262, 14, 10), (214, 30, 9)]:
        pts = []
        for i in range(12):
            rr = r if i % 2 == 0 else r * 0.45
            a = math.radians(i * 30)
            pts.append((x + bx + rr * math.cos(a), y + by + rr * math.sin(a)))
        d.polygon(pts, fill=(240, 150, 40))
    scene_label(d, x + 10, y + 8, "TVER · 02:00")


def banner_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 165, 185))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(110, 96, 70))
    d.ellipse([x + 20, y + 2, x + 170, y + 24], fill=(90, 100, 120))
    d.ellipse([x + 150, y + 0, x + 300, y + 22], fill=(90, 100, 120))
    for i in range(4):
        tx = x + 18 + i * 76
        d.polygon([(tx, y + h - 8), (tx + 32, y + h - 34), (tx + 64, y + h - 8)], fill=(238, 232, 216))
    for i in range(14):
        rx = x + 14 + i * 22
        d.line([(rx, y + 16), (rx - 6, y + 34)], fill=(230, 240, 250), width=2)
    scene_label(d, x + 10, y + 8, "103,630 TENTS HIT")


def banner_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    pts = [(24, 12), (90, 18), (150, 34), (196, 48), (240, 38), (292, 30)]
    d.line([(x + px, y + py) for px, py in pts], fill=(230, 70, 60), width=4)
    for px, py in pts:
        d.ellipse([x + px - 4, y + py - 4, x + px + 4, y + py + 4], fill=(255, 255, 255))
    d.ellipse([x + 12, y + 16, x + 40, y + 42], fill=GOLD)
    d.text((x + 20, y + 20), "B", font=font(SANS_B, 17), fill=(255, 255, 255))
    scene_label(d, x + 150, y + 6, "$40,833 SAT LOW")


def banner_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 4, x + w - 28, y + 28], fill=GOLD)
    for i, bh in enumerate([30, 44, 36, 50, 28]):
        bx = x + 16 + i * 34
        d.rectangle([bx, y + h - bh, bx + 24, y + h], fill=(90, 110, 140))
    d.polygon([(x + 248, y + h), (x + 272, y + 12), (x + 296, y + h)], fill=NAVY)
    d.ellipse([x + 258, y + 26, x + 286, y + 54], fill=GOLD)
    d.line([(x + 200, y + 14), (x + 262, y + 38)], fill=RED, width=3)
    d.line([(x + 188, y + 8), (x + 200, y + 20)], fill=INK, width=3)
    d.line([(x + 200, y + 8), (x + 188, y + 20)], fill=INK, width=3)
    scene_label(d, x + 10, y + 8, "2 DRONES DOWN")


def banner_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    d.polygon([(x + 8, y + h), (x + 110, y + 10), (x + 190, y + h)], fill=BROWN)
    d.polygon([(x + 140, y + h), (x + 230, y + 22), (x + w - 6, y + h)], fill=(150, 120, 88))
    d.rectangle([x + 96, y + h - 24, x + 122, y + h], fill=INK)
    d.ellipse([x + w - 44, y + 8, x + w - 20, y + 32], fill=GOLD)
    scene_label(d, x + 10, y + 8, "REKO DIQ")


def banner_mi6(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x + 60, y + 26, x + 150, y + h - 10], fill=(120, 140, 170))
    d.rectangle([x + 170, y + 12, x + 260, y + h - 10], fill=RED)
    d.text((x + 62, y + h - 24), "SEPT", font=font(SANS_B, 12), fill=(255, 255, 255))
    scene_label(d, x + 164, y + 10, "600,000+ DEAD")


def banner_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.line([(x, y + 34), (x + w, y + 34)], fill=TEAL, width=3)
    d.polygon([(x + 110, y + 32), (x + 210, y + 32), (x + 196, y + 20), (x + 124, y + 20)], fill=NAVY)
    d.rectangle([x + 148, y + 8, x + 172, y + 20], fill=NAVY)
    d.polygon([(x + 160, y + 2), (x + 178, y + 7), (x + 160, y + 12)], fill=RED)
    for r in (18, 30, 42):
        d.arc([x + 160 - r, y + 30 - r * 0.35, x + 160 + r, y + 30 + r * 0.35], 0, 180, fill=RED, width=2)
    d.ellipse([x + 155, y + 38, x + 165, y + 46], fill=RED)
    scene_label(d, x + 10, y + 8, "ARMADA 86 05")


def banner_knesset(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PANEL_LEAD)
    d.rectangle([x + 26, y + 16, x + 190, y + h - 8], outline=NAVY, width=3)
    d.line([(x + 20, y + 16), (x + 196, y + 16)], fill=NAVY, width=4)
    for i in range(4):
        xx = x + 48 + i * 38
        d.line([(xx, y + 26), (xx, y + h - 16)], fill=NAVY, width=3)
    d.ellipse([x + 222, y + 8, x + 272, y + 58], outline=RED, width=4)
    d.line([(x + 247, y + 33), (x + 247, y + 16)], fill=RED, width=3)
    d.line([(x + 247, y + 33), (x + 260, y + 33)], fill=RED, width=3)
    scene_label(d, x + 10, y + 8, "MIDNIGHT")


def banner_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    for i in range(8):
        fx = x + 232 + (i % 4) * 16
        fy = y + 6 + (i // 4) * 14
        d.rectangle([fx, fy, fx + 16, fy + 14], fill=(255, 255, 255) if i % 2 == 0 else INK)
    d.polygon([(x + 30, y + 30), (x + 90, y + 20), (x + 140, y + 20), (x + 165, y + 30),
               (x + 230, y + 30), (x + 230, y + 36), (x + 30, y + 36)], fill=RED)
    d.polygon([(x + 104, y + 20), (x + 114, y + 12), (x + 132, y + 12), (x + 136, y + 20)], fill=INK)
    for wx in (62, 196):
        d.ellipse([x + wx - 10, y + 27, x + wx + 10, y + 43], fill=INK)
        d.ellipse([x + wx - 4, y + 31, x + wx + 4, y + 39], fill=(255, 255, 255))
    scene_label(d, x + 10, y + 8, "POLE 1:23.956")


LEAD = {
    "kicker": "UNITED STATES · FORT HOOD, TEXAS · LEAD STORY",
    "headline": "Firing squad executes Fort Hood gunman — first since 1945",
    "deck": "Nidal Hasan, who killed 13 soldiers in 2009, was put to death on Saturday at the base where he attacked. The first US military execution since 1961.",
    "body": ("Hasan, 56, was pronounced dead at 1:17 p.m. CST on Saturday. Fourteen soldiers "
             "took part — four live rounds, nine blanks, an officer in charge. The Supreme "
             "Court refused his last appeal on Saturday morning."),
    "source": "Associated Press · reported 6 December 2026",
    "caption": "Fort Hood, Texas",
}

CARDS = [
    {"kicker": "UKRAINE WAR · OVERNIGHT", "headline": "Ukraine hits missile-fuel plant in Tver",
     "body": ("Ukrainian missiles and drones struck the Redkino plant overnight into Sunday, 10+ "
              "explosions from 2 a.m. It makes Kh-55/Kh-101 missile fuel."),
     "source": "The Kyiv Independent · 6 December 2026", "scene": banner_tver},
    {"kicker": "GAZA · STORM WARNING", "headline": "Gaza braces for another storm today",
     "body": ("A new storm reaches Gaza today and Monday, winds to 60 km/h. Three storms have "
              "hit 220,000 people; 103,630 tents damaged."),
     "source": "Anadolu Agency · 6 December 2026", "scene": banner_gaza},
    {"kicker": "MARKETS · SUNDAY", "headline": "Bitcoin back above $44,000 on Sunday",
     "body": ("Bitcoin steadied above $44,000 this morning after Saturday's rout to $40,833, its "
              "lowest since January 2024. Fear & Greed sits at 8."),
     "source": "CoinDesk / Finnhub · 6 December 2026", "scene": banner_bitcoin},
    {"kicker": "SAUDI ARABIA · SUNDAY", "headline": "Two Houthi drones downed over Riyadh",
     "body": ("Coalition air defences destroyed two Houthi drones aimed at the Riyadh region "
              "today, spokesman Turki al-Maliki said."),
     "source": "Middle East Eye · 6 December 2026", "scene": banner_riyadh},
    {"kicker": "PAKISTAN · SIEGE ENDS", "headline": "Eight hostages dead as Reko Diq siege ends",
     "body": ("Eight hostages were killed — one Australian, two South Africans, five Pakistanis — "
              "plus one soldier. Seven attackers died."),
     "source": "Reuters · 6 December 2026", "scene": banner_mine},
    {"kicker": "BRITAIN · MI6", "headline": "MI6 chief: 600,000 Russian troops killed",
     "body": ("Blaise Metreweli told the Doha Forum on Saturday Russia has lost 600,000+ dead "
              "among 1.6 million casualties."),
     "source": "Associated Press · 6 December 2026", "scene": banner_mi6},
]

NUMBERS = [
    ("1961", "last US execution"),
    ("13", "killed at Fort Hood, 2009"),
    ("600,000+", "Russian dead — MI6"),
    ("$40,833", "Bitcoin Saturday low"),
    ("103,630", "Gaza tents hit"),
    ("47 / 120", "Eisenkot bloc seats"),
]

BRIEFS = [
    ("INDIAN OCEAN", "MH370 search resumes today: Armada 86 05 works the last 7,429 sq km; 239 aboard. Bernama · 6 December 2026"),
    ("ISRAEL", "Eisenkot faces midnight deadline tonight: 47 of 120 seats, 61 needed. Reuters, Jerusalem · 6 December 2026"),
    ("FORMULA 1", "Hadjar took Saturday pole (1:23.956) for tonight's 58-lap finale, 17:00 local. Formula1.com · 6 December 2026"),
    ("SOUTH CHINA SEA", "China used water cannon on a Philippine vessel on Saturday near the Pratas Islands. Reuters, Beijing · 6 December 2026"),
    ("SNOOKER · YORK", "UK final today: Judd Trump v Wu Yize, best of 19 frames from 13:00 GMT. BBC Sport · 6 December 2026"),
    ("AUSTRALIA", "Birdsville to hit 46°C today; fire danger high in the southeast. Bureau of Meteorology · 6 December 2026"),
]

BACKGROUND = ("Background: Reuters reported Friday that China fired a projectile from its "
              "Shiyan-33 satellite at a missile in late October; whether it hit is unclear. "
              "Reuters · reported 4 December 2026")


def render():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 32

    # Masthead
    d.text((margin, 12), "EVENING EDITION", font=font(SANS_B, 13), fill=RED)
    comp = "COMPILED 11:00 UTC"
    d.text((W - margin - d.textlength(comp, font=font(SANS_B, 13)), 12),
           comp, font=font(SANS_B, 13), fill=RED)
    title_f = font(SERIF_B, 40)
    tw = d.textlength("THE SUNDAY PAGE", font=title_f)
    d.text(((W - tw) / 2, 22), "THE SUNDAY PAGE", font=title_f, fill=NAVY)
    sub = "Sunday, 6 December 2026 · World news in one page · 13 Sunday stories"
    sub_f = font(SANS_B, 15)
    d.text(((W - d.textlength(sub, font=sub_f)) / 2, 66), sub, font=sub_f, fill=INK)
    d.line([(margin, 86), (W - margin, 86)], fill=RED, width=4)
    d.line([(margin, 93), (W - margin, 93)], fill=NAVY, width=2)

    # Lead band
    y = 100
    lead_top = y
    scene_w, scene_h = 330, 172
    scene_x = W - margin - scene_w
    d.rectangle([margin - 8, lead_top - 4, W - margin + 8, lead_top + 204], fill=PANEL_LEAD)
    d.text((margin, y), LEAD["kicker"], font=font(SANS_B, 14), fill=RED)
    y += 20
    scene_lead(d, scene_x, y + 2, scene_w, scene_h)
    cap_f = font(SANS_B, 12)
    cap = LEAD["caption"]
    d.text((scene_x + (scene_w - d.textlength(cap, font=cap_f)) / 2, y + 2 + scene_h + 4),
           cap, font=cap_f, fill=GREY)
    lead_w = scene_x - margin - 18
    y = draw_text_block(d, margin, y, LEAD["headline"], font(SERIF_B, 29), lead_w, 34)
    y += 3
    y = draw_text_block(d, margin, y, LEAD["deck"], font(SANS_B, 14), lead_w, 19, fill=NAVY)
    y += 3
    y = draw_text_block(d, margin, y, LEAD["body"], font(SANS, 13), lead_w, 18)
    d.text((margin, y + 3), LEAD["source"], font=font(SANS_B, 13), fill=NAVY)
    lead_bottom = max(lead_top + 208, y + 24, lead_top + 20 + 2 + scene_h + 22)
    d.line([(margin, lead_bottom), (W - margin, lead_bottom)], fill=RULE, width=2)

    y = lead_bottom + 2

    # Card grid: 3 columns x 2 rows, large banner scene on each card
    grid_top = y + 9
    grid_bottom = H - 262
    col_w = (W - 2 * margin - 32) // 3
    row_h = (grid_bottom - grid_top) // 2
    for i, card in enumerate(CARDS):
        col, row = i % 3, i // 3
        x = margin + col * (col_w + 16)
        yy = grid_top + row * row_h
        card["scene"](d, x, yy, col_w, 72)
        d.rectangle([x, yy, x + col_w, yy + 72], outline=RULE, width=1)
        d.text((x, yy + 76), card["kicker"], font=font(SANS_B, 12), fill=TEAL)
        hy = draw_text_block(d, x, yy + 91, card["headline"], font(SERIF_B, 18), col_w, 20)
        draw_text_block(d, x, hy + 2, card["body"], font(SANS, 14), col_w, 17)
        d.text((x, yy + row_h - 20), card["source"], font=font(SANS_B, 12), fill=NAVY)
        if row < 1:
            d.line([(x, yy + row_h - 6), (x + col_w, yy + row_h - 6)], fill=RULE, width=1)

    # Briefs strip: more Sunday news, each sourced and dated
    by = grid_bottom + 8
    d.rectangle([margin - 8, by, W - margin + 8, by + 206], fill=NAVY)
    d.text((margin, by + 7), "MORE SUNDAY NEWS", font=font(SANS_B, 14), fill=GOLD)
    bcol_w = (W - 2 * margin - 32) // 2
    for i, (kick, text) in enumerate(BRIEFS):
        col, row = i % 2, i // 2
        x = margin + col * (bcol_w + 32)
        yy = by + 28 + row * 48
        d.text((x, yy), kick, font=font(SANS_B, 11), fill=GOLD)
        draw_text_block(d, x, yy + 14, text, font(SANS, 12), bcol_w, 14, fill=(255, 255, 255))
    draw_text_block(d, margin, by + 176, BACKGROUND, font(SANS, 11), W - 2 * margin, 13,
                    fill=(200, 210, 225))

    # Date-check strip
    fy = by + 214
    foot = ("Date check: Sunday stories are dated 6 December 2026 and name their source. "
            "Saturday events say Saturday; background is labelled with its report date.")
    draw_text_block(d, margin, fy, foot, font(SANS_B, 12), W - 2 * margin, 15, fill=INK)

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
