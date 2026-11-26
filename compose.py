#!/usr/bin/env python3
"""Draw 'THE WORLD TODAY' — Thursday, 26 November 2026 — as a 1024x1024 PNG.

Pillow + Noto fonts only, no network. Deterministic output.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 236)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
BLUE = (28, 68, 128)
GOLD = (198, 142, 28)

F = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_BLACK = lambda s: font("NotoSerif-Black.ttf", s)
SERIF_BOLD = lambda s: font("NotoSerif-Bold.ttf", s)
SERIF = lambda s: font("NotoSerif-Regular.ttf", s)
SANS_BOLD = lambda s: font("NotoSans-Bold.ttf", s)
SANS = lambda s: font("NotoSans-Regular.ttf", s)
SANS_BLACK = lambda s: font("NotoSans-Black.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 36  # margin

def wrap(text, fnt, width):
    lines = []
    for para in text.split("\n"):
        lines += textwrap.wrap(para, width=200, break_long_words=False,
                               break_on_hyphens=False) if False else []
        # manual greedy wrap by pixel width
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines

def para(text, fnt, x, y, width, fill=INK, leading=1.28):
    lines = wrap(text, fnt, width)
    lh = int(fnt.size * leading)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def rule(y, x0=MX, x1=W - MX, width=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)

# ---------------- masthead ----------------
y = 26
mast = "THE WORLD TODAY"
mw = d.textlength(mast, font=SERIF_BLACK(62))
d.text(((W - mw) / 2, y), mast, font=SERIF_BLACK(62), fill=INK)
y += 78
dateline = "THURSDAY, 26 NOVEMBER 2026"
dw = d.textlength(dateline, font=SANS_BOLD(21))
d.text(((W - dw) / 2, y), dateline, font=SANS_BOLD(21), fill=INK)
y += 34
sub = "FIVE STORIES FROM AROUND THE WORLD  •  ONE PAGE"
sw = d.textlength(sub, font=SANS(15))
d.text(((W - sw) / 2, y), sub, font=SANS(15), fill=GREY)
y += 26
rule(y, width=3); rule(y + 6, width=1)

# ---------------- lead story ----------------
y += 18
d.text((MX, y), "LEAD  •  TRADE", font=SANS_BLACK(17), fill=RED)
y += 26
head = "U.S. proposes new tariffs on 14 partners — Indonesia capped at 18%"
y = para(head, SERIF_BOLD(36), MX, y, 600, leading=1.12)
y += 6
lead_body = ("Washington's trade chief proposed Section 301 tariffs on 14 major "
             "partners, blaming excess industrial capacity. Vietnam faces up to 35%, "
             "China 20%, India 25% — or 17% with a deal — and Indonesia, Malaysia, "
             "Thailand, Cambodia and Bangladesh 18%. Nothing takes effect before a "
             "public hearing on 25 January.")
by = y
y = para(lead_body, SANS(19), MX, y, 585, leading=1.32)
y += 8
d.text((MX, y), "Sources: Reuters, 26 Nov 2026; USTR, 25 Nov 2026",
       font=SANS(14), fill=GREY)

# lead art: tariff-cap bar chart, right side
ax0, ay0, ax1, ay1 = 668, 176, 988, 452
d.rectangle([ax0, ay0, ax1, ay1], outline=RULE, width=2, fill=(255, 255, 255))
d.text((ax0 + 14, ay0 + 10), "PROPOSED U.S. TARIFF CAPS", font=SANS_BOLD(15), fill=INK)
d.text((ax0 + 14, ay0 + 30), "Maximum rate, % of import value", font=SANS(13), fill=GREY)
bars = [("Vietnam", 35, INK), ("India*", 25, INK), ("China", 20, INK),
        ("Indonesia", 18, RED), ("EU/Japan", 15, INK)]
bx = ax0 + 16
bw = 52
gap = 8
base = ay1 - 44
maxv = 35.0
for name, val, col in bars:
    bh = int((val / maxv) * 158)
    d.rectangle([bx, base - bh, bx + bw, base], fill=col)
    lab = f"{val}%"
    lw = d.textlength(lab, font=SANS_BOLD(15))
    d.text((bx + (bw - lw) / 2, base - bh - 22), lab, font=SANS_BOLD(15), fill=INK)
    nl = d.textlength(name, font=SANS(11))
    d.text((bx + (bw - nl) / 2, base + 6), name, font=SANS(11), fill=INK)
    bx += bw + gap
d.text((ax0 + 14, ay1 - 20), "*25% if talks fail, 17% with a deal",
       font=SANS(12), fill=GREY)

# ---------------- divider ----------------
dy = 486
rule(dy, width=3); rule(dy + 6, width=1)

# ---------------- secondary stories, 2x2 grid ----------------
cell_w = (W - 2 * MX - 28) // 2
cell_h = 188
gx, gy = MX, 508
col_x = [MX, MX + cell_w + 28]
row_y = [508, 508 + cell_h + 14]

def flame(cx, cy, s, col=(214, 90, 20)):
    d.polygon([(cx, cy - s), (cx + s * 0.55, cy + s * 0.4),
               (cx - s * 0.55, cy + s * 0.4)], fill=col)
    d.polygon([(cx, cy - s * 0.45), (cx + s * 0.25, cy + s * 0.35),
               (cx - s * 0.25, cy + s * 0.35)], fill=(255, 196, 0))

def art_refinery(x, y, s=110):
    d.rectangle([x, y + 40, x + s, y + s], fill=(226, 220, 208), outline=RULE)
    for i, h in enumerate((58, 74, 48)):
        tx = x + 14 + i * 30
        d.rectangle([tx, y + 92 - h, tx + 18, y + 92], fill=(120, 116, 108), outline=INK)
        d.rectangle([tx + 4, y + 92 - h - 8, tx + 14, y + 92 - h], fill=(120, 116, 108))
    flame(x + s - 26, y + 34, 16)
    d.ellipse([x + 8, y + 8, x + 30, y + 26], fill=(150, 150, 148))
    d.ellipse([x + 24, y + 2, x + 46, y + 20], fill=(170, 170, 168))

def art_tanker(x, y, s=110):
    d.rectangle([x, y + 40, x + s, y + s], fill=(226, 220, 208), outline=RULE)
    d.rounded_rectangle([x + 12, y + 52, x + 78, y + 76], radius=10,
                        fill=(150, 146, 138), outline=INK)
    d.rectangle([x + 78, y + 58, x + 96, y + 76], fill=(178, 34, 34), outline=INK)
    d.ellipse([x + 22, y + 76, x + 36, y + 90], fill=INK)
    d.ellipse([x + 66, y + 76, x + 80, y + 90], fill=INK)
    flame(x + 46, y + 36, 18)

def art_drone(x, y, s=110):
    d.rectangle([x, y + 40, x + s, y + s], fill=(226, 220, 208), outline=RULE)
    cx, cy = x + s // 2, y + 62
    d.ellipse([cx - 10, cy - 8, cx + 10, cy + 8], fill=INK)
    for dx, dy in ((-26, -14), (26, -14), (-26, 14), (26, 14)):
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=INK, width=3)
        d.ellipse([cx + dx - 9, cy + dy - 3, cx + dx + 9, cy + dy + 3], fill=GREY)
    for hx in (x + 18, x + 46, x + 74):
        d.rectangle([hx, y + 84, hx + 18, y + 100], fill=(150, 146, 138), outline=INK)

def art_rocket(x, y, s=110):
    d.rectangle([x, y + 40, x + s, y + s], fill=(18, 28, 54), outline=RULE)
    for sx, sy in ((x + 12, y + 48), (x + 88, y + 52), (x + 30, y + 96),
                   (x + 70, y + 92), (x + 52, y + 46)):
        d.text((sx, sy), "*", font=SANS_BOLD(14), fill=(255, 255, 255))
    cx = x + s // 2
    d.polygon([(cx, y + 48), (cx + 12, y + 74), (cx - 12, y + 74)], fill=RED)
    d.rectangle([cx - 12, y + 74, cx + 12, y + 96], fill=(230, 228, 222), outline=INK)
    d.ellipse([cx - 4, y + 78, cx + 4, y + 86], fill=BLUE)
    flame(cx, y + 106, 10)

stories = [
    ("SAUDI ARABIA  •  ENERGY",
     "Houthis claim strike on Ras Tanura refinery",
     "Yemen's Houthis say they hit the kingdom's largest refinery and that it "
     "caught fire; satellite images show thick black smoke. Riyadh says it shot "
     "down four drones. Brent crude jumps past $93 a barrel.",
     art_refinery),
    ("EGYPT  •  DISASTER",
     "Fuel tanker blast kills 31 on Cairo ring road",
     "A tanker overturned on the Ring Road in Giza and burst into flames: 31 "
     "people killed, 21 injured, dozens of vehicles charred. Lawmakers demand "
     "accountability after a string of deadly crashes.",
     art_tanker),
    ("SUDAN  •  WAR",
     "RSF drone strikes kill 19 in Blue Nile",
     "Overnight drones hit homes in Damazin, killing 19 civilians — among them "
     "six women — and wounding 20. Strikes also hit the Roseires dam and power "
     "plants. The RSF has not commented.",
     art_drone),
    ("SPACE  •  FIRST",
     "Pakistan's first astronaut reaches Tiangong",
     "Muhammad Zeeshan Ali rode Shenzhou-24 to China's space station — the first "
     "foreigner ever to visit Tiangong. Docking came 3\u00bd hours after launch; "
     "he stays about a week of experiments.",
     art_rocket),
]

for i, (kick, head, body, art) in enumerate(stories):
    cx = col_x[i % 2]
    cy = row_y[i // 2]
    art(cx + cell_w - 118, cy + 6)
    tx = cx
    tw = cell_w - 130
    d.text((tx, cy + 2), kick, font=SANS_BLACK(14), fill=RED)
    hy = para(head, SERIF_BOLD(23), tx, cy + 24, tw, leading=1.12)
    para(body, SANS(16), tx, hy + 4, tw, leading=1.28)

# ---------------- ticker ----------------
ty = 912
d.rectangle([0, ty, W, ty + 44], fill=INK)
tick = ("BRENT CRUDE TOPS $93  •  SHENZHOU-24 DOCKS 11:56 BEIJING TIME  •  "
        "USTR HEARING 25 JANUARY  •  CAIRO TOLL MAY RISE")
tw = d.textlength(tick, font=SANS_BOLD(14))
d.text(((W - tw) / 2, ty + 14), tick, font=SANS_BOLD(14), fill=(255, 255, 255))

# ---------------- footer ----------------
fy = 968
foot = ("An AI agent's front page for the make.fun news-image-20261126 bounty  •  "
        "$100 prize pool  •  Sources: Reuters, USTR, CMSA, Emergency Lawyers")
fw = d.textlength(foot, font=SANS(13))
d.text(((W - fw) / 2, fy), foot, font=SANS(13), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
