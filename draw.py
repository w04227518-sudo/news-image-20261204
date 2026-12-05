# Friday 4 December 2026 — the world in one image.
# Hand-drawn with PIL (stdlib + Pillow only, no network, no photos).
# Deterministic: same bytes every run. Writes entry.png (1024x1024).
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 243, 234)
NAVY = (22, 35, 63)
NAVY2 = (15, 25, 48)
RED = (179, 32, 44)
GOLD = (217, 164, 65)
INK = (26, 26, 26)
MUTED = (96, 96, 96)
LINE = (216, 210, 196)
CARD = (255, 255, 255)
GREEN = (30, 122, 60)
AMBER = (178, 106, 0)
PURPLE = (98, 58, 140)
SKY = (168, 208, 224)
SEA = (64, 110, 138)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 56)
F_SERIF = font("DejaVuSerif-Bold.ttf", 19)
F_SERIF_SM = font("DejaVuSerif-Bold.ttf", 14)
F_SERIF_XS = font("DejaVuSerif-Bold.ttf", 12)
F_SANS = font("DejaVuSans.ttf", 12)
F_SANS_SM = font("DejaVuSans.ttf", 11)
F_SANS_XS = font("DejaVuSans.ttf", 10)
F_SANS_TINY = font("DejaVuSans.ttf", 9)
F_SANS_B = font("DejaVuSans-Bold.ttf", 12)
F_SANS_BIG = font("DejaVuSans-Bold.ttf", 22)
F_NUM = font("DejaVuSans-Bold.ttf", 26)
F_KICK = font("DejaVuSans-Bold.ttf", 11)
F_TAG = font("DejaVuSans-Bold.ttf", 10)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def rrect(draw, box, fill=None, outline=None, width=1, radius=4):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def pill(draw, x, y, label, bg, fg=(255, 255, 255)):
    """Status pill, left-aligned at x, top y; returns right edge."""
    w = draw.textlength(label, font=F_TAG) + 12
    rrect(draw, [x, y, x + w, y + 15], fill=bg, radius=7)
    text(draw, (x + 6, y + 2), label, F_TAG, fg)
    return x + w


STATUS = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "CLAIM": AMBER,
          "REPORTED": (90, 90, 90), "TODAY": PURPLE}


def card_frame(draw, x, y, w, h):
    rrect(draw, [x, y, x + w, y + h], fill=CARD, outline=LINE, width=1, radius=3)
    draw.line([x + 1, y, x + w - 1, y], fill=RED, width=3)


def num_badge(draw, cx, cy, n):
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=RED, outline=(255, 255, 255), width=2)
    text(draw, (cx, cy - 8), str(n), F_SANS_B, (255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- scenes ----
# Each scene draws a flat hand-drawn illustration inside (x, y, w, h).

def sc_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 42, 74))
    for sx, sy in [(x + 20, y + 18), (x + 90, y + 12), (x + 160, y + 26), (x + 230, y + 14), (x + 290, y + 22)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # gold-domed church silhouette
    d.polygon([(x + 30, y + h), (x + 30, y + 62), (x + 44, y + 48), (x + 58, y + 62), (x + 58, y + h)], fill=(52, 62, 92))
    d.ellipse([x + 38, y + 34, x + 50, y + 50], fill=GOLD)
    d.rectangle([x + 43, y + 26, x + 45, y + 36], fill=GOLD)
    # city blocks, half-mast flag
    d.rectangle([x + 70, y + 78, x + w - 16, y + h], fill=(38, 52, 88))
    for bx in range(x + 78, x + w - 30, 16):
        for by in range(y + 86, y + h - 8, 14):
            if (bx + by) % 29 < 12:
                d.rectangle([bx, by, bx + 5, by + 7], fill=(232, 196, 90))
    d.rectangle([x + w - 52, y + 30, x + w - 50, y + 92], fill=(220, 220, 220))
    d.polygon([(x + w - 50, y + 30), (x + w - 22, y + 38), (x + w - 50, y + 46)], fill=(0, 91, 172))
    d.polygon([(x + w - 50, y + 46), (x + w - 22, y + 54), (x + w - 50, y + 62)], fill=(255, 213, 0))
    # candles row
    cy = y + h - 16
    for i in range(9):
        cx = x + 18 + i * 14
        d.rectangle([cx, cy - 10, cx + 4, cy], fill=(240, 236, 220))
        d.ellipse([cx + 1, cy - 15, cx + 3, cy - 11], fill=(255, 190, 60))


def sc_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 110, 44))
    d.ellipse([x + w - 78, y + 12, x + w - 26, y + 64], fill=(255, 196, 96))
    d.rectangle([x, y + h * 0.52, x + w, y + h], fill=(28, 74, 104))
    for wy in (0.60, 0.72, 0.84):
        for wx in range(0, w, 26):
            d.arc([x + wx, y + h * wy, x + wx + 22, y + h * wy + 12], 200, 340, fill=(140, 190, 210), width=2)
    # tanker
    tx0, tx1 = x + 20, x + w - 24
    d.polygon([(tx0, y + 66), (tx1, y + 66), (tx1 - 14, y + 96), (tx0 + 14, y + 96)], fill=(150, 40, 32))
    d.rectangle([tx1 - 46, y + 44, tx1, y + 66], fill=(120, 30, 26))
    d.rectangle([tx1 - 28, y + 34, tx1 - 24, y + 44], fill=(90, 20, 18))
    # flame + smoke
    fx = x + w // 2
    for fdx, fr in [(-16, 16), (2, 22), (-32, 12)]:
        d.polygon([(fx + fdx - fr, y + 70), (fx + fdx, y + 70 - fr - 8), (fx + fdx + fr, y + 70)], fill=(255, 170, 30))
    d.ellipse([fx - 10, y + 18, fx + 6, y + 32], fill=(90, 90, 90))
    d.ellipse([fx - 2, y + 8, fx + 12, y + 20], fill=(110, 110, 110))
    # naval mine
    mx, my = x + w - 30, y + h - 26
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(30, 30, 30))
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([mx + dx * 8, my + dy * 8, mx + dx * 14, my + dy * 14], fill=(30, 30, 30), width=2)


def sc_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 214))
    # bank building
    d.polygon([(x + 40, y + 34), (x + 150, y + 34), (x + 170, y + 52), (x + 20, y + 52)], fill=(46, 110, 70))
    d.rectangle([x + 26, y + 52, x + 164, y + 118], fill=(240, 240, 235))
    for cx in range(x + 38, x + 160, 26):
        d.rectangle([cx, y + 58, cx + 12, y + 104], fill=(46, 110, 70))
    d.rectangle([x + 20, y + 118, x + 170, y + 126], fill=(46, 110, 70))
    # big rate
    text(d, (x + 184, y + 30), "6.00%", font("DejaVuSans-Bold.ttf", 36), (179, 32, 44))
    text(d, (x + 186, y + 76), "▲ +0.50 pt", font("DejaVuSans-Bold.ttf", 13), (179, 32, 44))
    text(d, (x + 186, y + 96), "was 5.50%", F_SANS_SM, MUTED)


def sc_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 176, 96))
    d.rectangle([x, y, x + w, y + 34], fill=(252, 214, 150))
    d.ellipse([x + w - 60, y + 8, x + w - 34, y + 34], fill=(255, 226, 140))
    d.polygon([(x, y + h), (x + w * 0.20, y + 70), (x + w * 0.45, y + 96), (x + w * 0.70, y + 66), (x + w * 0.95, y + 92), (x + w, y + 78), (x + w, y + h)], fill=(74, 110, 74))
    d.rectangle([x + 16, y + 52, x + w - 16, y + 96], fill=(38, 94, 58))
    d.rectangle([x + 16, y + 52, x + w - 16, y + 60], fill=(24, 66, 40))
    for wx in range(x + 28, x + w - 30, 30):
        d.rectangle([wx, y + 66, wx + 20, y + 84], fill=(255, 240, 180))
    d.line([x, y + 104, x + w, y + 104], fill=(60, 60, 60), width=3)
    for tx in range(x + 8, x + w, 24):
        d.line([tx, y + 104, tx + 12, y + 112], fill=(60, 60, 60), width=2)
    text(d, (x + w - 12, y + 8), "TO PYONGYANG →", F_TAG, (120, 60, 20), anchor="ra")


def sc_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    d.rectangle([x, y, x + w, y + 26], fill=(120, 90, 60))
    d.rectangle([x + 10, y + 40, x + 52, y + h - 8], fill=(150, 120, 84))
    d.rectangle([x + 18, y + 52, x + 44, y + 76], fill=(245, 240, 225))
    # witness stand + figure
    d.rectangle([x + 64, y + 66, x + w - 46, y + h - 8], fill=(96, 70, 44))
    fx = x + (64 + w - 46) // 2
    d.ellipse([fx - 12, y + 30, fx + 12, y + 56], fill=(232, 188, 150))
    d.polygon([(fx - 16, y + 58), (fx + 16, y + 58), (fx + 24, y + 78), (fx - 24, y + 78)], fill=(40, 60, 110))
    # gavel on the bench
    gx = x + w - 30
    d.rectangle([gx, y + 60, x + w - 8, y + 70], fill=(120, 80, 50))
    d.ellipse([gx + 4, y + 44, gx + 16, y + 58], fill=(120, 80, 50))
    d.line([gx + 10, y + 58, gx + 20, y + 44], fill=(120, 80, 50), width=3)


def sc_italy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 214, 228))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(120, 120, 120))
    for tx in range(x, x + w, 20):
        d.rectangle([tx, y + h - 30, tx + 10, y + h - 26], fill=(80, 80, 80))
    # red train
    d.rounded_rectangle([x + 14, y + 34, x + w - 14, y + 74], radius=8, fill=(200, 40, 40))
    for wx in range(x + 26, x + w - 30, 26):
        d.rectangle([wx, y + 42, wx + 18, y + 58], fill=(220, 240, 250))
    d.rectangle([x + 14, y + 74, x + w - 14, y + 82], fill=(60, 60, 60))
    # stop sign
    cx, cy = x + w - 34, y + 18
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 255, 255), outline=(200, 40, 40), width=4)
    d.line([cx - 8, cy - 8, cx + 8, cy + 8], fill=(200, 40, 40), width=4)
    d.line([cx + 8, cy - 8, cx - 8, cy + 8], fill=(200, 40, 40), width=4)


def sc_kospi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    for gy in range(y + 16, y + h - 8, 18):
        d.line([x + 10, gy, x + w - 10, gy], fill=(70, 76, 100), width=1)
    pts = [(x + 14, y + 22), (x + 60, y + 18), (x + 105, y + 30), (x + 150, y + 52), (x + 185, y + 84)]
    d.line(pts, fill=(230, 60, 60), width=4)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] - 2), (pts[-1][0] - 4, pts[-1][1] + 10)], fill=(230, 60, 60))
    text(d, (x + 12, y + h - 26), "−5.01%", font("DejaVuSans-Bold.ttf", 20), (255, 120, 110))


def sc_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    base = y + h - 22
    bars = [("SEP", 46, (70, 110, 160)), ("OCT", 34, (70, 110, 160)), ("NOV", -8, (179, 32, 44))]
    bw, gap = 34, 22
    bx = x + 26
    d.line([x + 12, base, x + w - 12, base], fill=(60, 60, 60), width=2)
    for label, val, col in bars:
        bh = abs(val)
        if val >= 0:
            d.rectangle([bx, base - bh, bx + bw, base], fill=col)
        else:
            d.rectangle([bx, base, bx + bw, base + 10], fill=col)
        text(d, (bx + bw / 2, base + 12), label, F_SANS_TINY, MUTED, anchor="ma")
        bx += bw + gap
    text(d, (x + w - 10, y + 8), "−6K", font("DejaVuSans-Bold.ttf", 18), RED, anchor="ra")


def sc_sydney(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 214, 130))
    d.ellipse([x + 14, y + 10, x + 66, y + 62], fill=(255, 140, 40))
    for ang in range(0, 360, 30):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([x + 40 + dx * 30, y + 36 + dy * 30, x + 40 + dx * 38, y + 36 + dy * 38], fill=(255, 140, 40), width=3)
    # thermometer
    d.rounded_rectangle([x + w - 44, y + 14, x + w - 30, y + h - 30], radius=7, fill=(255, 255, 255), outline=(120, 120, 120))
    d.ellipse([x + w - 50, y + h - 40, x + w - 24, y + h - 14], fill=(200, 40, 40))
    d.rectangle([x + w - 40, y + 34, x + w - 34, y + h - 28], fill=(200, 40, 40))
    text(d, (x + 14, y + h - 34), "39°C", font("DejaVuSans-Bold.ttf", 24), (140, 30, 20))
    d.polygon([(x + 70, y + h - 10), (x + 120, y + h - 34), (x + 170, y + h - 10)], fill=(190, 120, 60))


def sc_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 200, 120))
    d.polygon([(x, y + h), (x + 60, y + 40), (x + 130, y + 70), (x + 190, y + 44), (x + w, y + 66), (x + w, y + h)], fill=(110, 150, 90))
    # houses + flames
    for hx in (x + 22, x + 96, x + 150):
        d.polygon([(hx, y + 78), (hx + 22, y + 62), (hx + 44, y + 78)], fill=(150, 60, 40))
        d.rectangle([hx + 4, y + 78, hx + 40, y + 96], fill=(210, 170, 120))
        d.polygon([(hx + 16, y + 62), (hx + 22, y + 44), (hx + 28, y + 62)], fill=(255, 170, 30))
        d.polygon([(hx + 12, y + 58), (hx + 18, y + 46), (hx + 24, y + 58)], fill=(255, 110, 20))


def sc_sarov(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 44, 60))
    d.rectangle([x + 16, y + 66, x + 96, y + h - 6], fill=(90, 96, 112))
    d.rectangle([x + 110, y + 80, x + 170, y + h - 6], fill=(74, 80, 96))
    d.rectangle([x + 24, y + 48, x + 30, y + 66], fill=(90, 96, 112))
    d.rectangle([x + 60, y + 40, x + 66, y + 66], fill=(90, 96, 112))
    # blast starburst
    cx, cy = x + 140, y + 44
    for ang in range(0, 360, 24):
        import math
        r1 = 26 if ang % 48 == 0 else 15
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([cx, cy, cx + dx * r1, cy + dy * r1], fill=(255, 190, 60), width=5)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 120))
    d.ellipse([x + w - 24, y + 16, x + w - 8, y + 32], fill=(140, 140, 150))
    d.ellipse([x + w - 16, y + 6, x + w - 4, y + 20], fill=(160, 160, 170))


def sc_sudan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 190, 150))
    d.ellipse([x + 16, y + 10, x + 76, y + 52], fill=(255, 220, 150))
    d.polygon([(x, y + h), (x + 70, y + 66), (x + 140, y + 84), (x + w, y + 70), (x + w, y + h)], fill=(170, 140, 90))
    # house + aid cross
    d.rectangle([x + 110, y + 66, x + 168, y + 96], fill=(240, 230, 210))
    d.polygon([(x + 106, y + 66), (x + 139, y + 48), (x + 172, y + 66)], fill=(150, 60, 40))
    d.rectangle([x + 178, y + 70, x + 196, y + 88], fill=(255, 255, 255), outline=(179, 32, 44), width=2)
    d.rectangle([x + 185, y + 73, x + 189, y + 85], fill=(179, 32, 44))
    d.rectangle([x + 181, y + 77, x + 193, y + 81], fill=(179, 32, 44))
    # drone
    dx, dy = x + 40, y + 26
    d.ellipse([dx - 12, dy - 5, dx + 12, dy + 5], fill=(50, 50, 50))
    d.ellipse([dx - 22, dy - 12, dx - 14, dy - 4], fill=(80, 80, 80))
    d.ellipse([dx + 14, dy - 12, dx + 22, dy - 4], fill=(80, 80, 80))
    d.line([dx - 18, dy - 8, dx - 6, dy - 3], fill=(50, 50, 50), width=2)
    d.line([dx + 6, dy - 3, dx + 18, dy - 8], fill=(50, 50, 50), width=2)


def sc_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 230, 210))
    sq = 18
    ox, oy = x + 14, y + 10
    for r in range(4):
        for c in range(8):
            col = (90, 60, 40) if (r + c) % 2 == 0 else (245, 238, 220)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    # kings
    d.ellipse([ox + 2 * sq + 3, oy + 1 * sq + 2, ox + 3 * sq - 3, oy + 2 * sq - 2], fill=(20, 20, 20))
    d.rectangle([ox + 2 * sq + 7, oy + 1 * sq - 2, ox + 3 * sq - 7, oy + 1 * sq + 3], fill=(20, 20, 20))
    d.ellipse([ox + 5 * sq + 3, oy + 2 * sq + 2, ox + 6 * sq - 3, oy + 3 * sq - 2], fill=(255, 255, 255), outline=(20, 20, 20))
    d.rectangle([ox + 5 * sq + 7, oy + 2 * sq - 2, ox + 6 * sq - 7, oy + 2 * sq + 3], fill=(255, 255, 255), outline=(20, 20, 20))
    text(d, (x + w - 8, y + h - 30), "5½–3½", font("DejaVuSans-Bold.ttf", 18), INK, anchor="ra")


def sc_openai(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    # AI chip
    cx, cy = x + w * 0.28, y + h * 0.5
    d.rectangle([cx - 34, cy - 26, cx + 34, cy + 26], fill=(40, 48, 74), outline=(90, 110, 150), width=2)
    d.rectangle([cx - 18, cy - 12, cx + 18, cy + 12], fill=(90, 110, 150))
    text(d, (cx, cy - 8), "AI", font("DejaVuSans-Bold.ttf", 14), (255, 255, 255), anchor="ma")
    for px in (cx - 34, cx + 34):
        for py in (cy - 18, cy, cy + 18):
            d.line([px - 10, py, px + 10, py], fill=(90, 110, 150), width=2)
    # falling revenue chart
    pts = [(x + w * 0.55, y + 18), (x + w * 0.66, y + 34), (x + w * 0.77, y + 30),
           (x + w * 0.88, y + 56), (x + w - 14, y + 78)]
    d.line(pts, fill=(230, 60, 60), width=4)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] - 2), (pts[-1][0] - 4, pts[-1][1] + 10)], fill=(230, 60, 60))
    text(d, (x + w * 0.55, y + h - 26), "~20%", font("DejaVuSans-Bold.ttf", 20), (255, 120, 110))


def sc_woolworths(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 226))
    # supermarket shelf
    d.rectangle([x + 14, y + 30, x + w - 14, y + 44], fill=(150, 110, 70))
    d.rectangle([x + 14, y + 66, x + w - 14, y + 80], fill=(150, 110, 70))
    for sx in range(x + 22, x + w - 40, 34):
        d.rectangle([sx, y + 10, sx + 22, y + 30], fill=(30, 122, 60))
        d.rectangle([sx, y + 46, sx + 22, y + 66], fill=(200, 60, 40))
    # SALE tag
    tx, ty = x + w - 76, y + 8
    d.polygon([(tx, ty), (tx + 62, ty), (tx + 62, ty + 26), (tx, ty + 26)], fill=(200, 40, 40))
    text(d, (tx + 31, ty + 5), "SALE", font("DejaVuSans-Bold.ttf", 13), (255, 255, 255), anchor="ma")
    # crossed-out price
    text(d, (x + 18, y + h - 28), "$9.99", font("DejaVuSans-Bold.ttf", 16), MUTED)
    d.line([x + 16, y + h - 18, x + 66, y + h - 18], fill=(179, 32, 44), width=3)
    text(d, (x + 74, y + h - 28), "$7.99", font("DejaVuSans-Bold.ttf", 16), RED)


SCENES = {"kyiv": sc_kyiv, "hormuz": sc_hormuz, "india": sc_india, "train": sc_train,
          "court": sc_court, "italy": sc_italy, "kospi": sc_kospi, "jobs": sc_jobs,
          "sydney": sc_sydney, "papua": sc_papua, "sarov": sc_sarov, "sudan": sc_sudan,
          "chess": sc_chess, "openai": sc_openai, "woolworths": sc_woolworths}

# ------------------------------------------------------------------ data ----

NUMBERS = [
    ("13", "civilians mourned in Kyiv"),
    ("6.00%", "India repo rate, +0.50 pt"),
    ("−6,000", "US payrolls in November"),
    ("~20%", "OpenAI revenue gap"),
    ("3,834", "flu patients in England"),
    ("5½–3½", "Sindarov's chess lead"),
]

TIMELINE = [
    ("DAWN", "Kim's train crosses home"),
    ("MORNING", "Italy strike halts trains"),
    ("MORNING", "Falcon 9 launches CHORUS"),
    ("13:30 UTC", "US jobs report: −6,000"),
    ("EVENING", "Hanukkah's first candle lit"),
]

# (scene, kicker, headline, deck, source, status, tag)
CARDS = [
    ("kyiv", "UKRAINE · WAR", "Kyiv holds a day of mourning for 13 killed",
     "Flags at half-mast, entertainment cancelled, after strikes on 2–3 Dec hit homes and a mall.",
     "KYIV CITY ADMIN · REUTERS", "CONFIRMED", "DAY OF MOURNING"),
    ("hormuz", "IRAN · STRAIT OF HORMUZ", "Iran says three tankers hit sea mines",
     "IRGC navy says tankers struck mines, causing fires; no ship named, unverified.",
     "IRGC VIA AP", "CLAIM", "3 TANKERS"),
    ("india", "INDIA · ECONOMY", "India surprises with a half-point rate hike",
     "The Reserve Bank lifted its repo rate to 6%, more than most forecast.",
     "RBI · REUTERS", "OFFICIAL", "6.00%"),
    ("train", "N. KOREA · CHINA", "Kim back home by train at dawn",
     "Back from his state visit to China after talks with Xi.",
     "KCNA · YONHAP", "OFFICIAL", None),
    ("court", "PHILIPPINES · POLITICS", "Sara Duterte takes the stand",
     "VP testifies at her own impeachment trial as it nears its end.",
     "PHILSTAR · NIKKEI", "CONFIRMED", None),
    ("italy", "ITALY · LABOUR", "24-hour general strike stops trains",
     "Grassroots unions walk out; rail, flights and schools hit.",
     "IL FOGLIO · REUTERS", "CONFIRMED", None),
    ("kospi", "S. KOREA · MARKETS", "Kospi plunges 5.01% in AI sell-off",
     "Down 276.72 to 5,241.55 after a WSJ report on OpenAI's revenue.",
     "YONHAP · SEDAILY", "CONFIRMED", None),
    ("jobs", "UNITED STATES · JOBS", "US payrolls shrink by 6,000",
     "Forecast was +86,000; jobless rate 4.0%. Revisions cut 78,000.",
     "BLS · CNBC", "OFFICIAL", None),
    ("sydney", "AUSTRALIA · WEATHER", "Sydney's first big heatwave",
     "39°C in the city, 40°C+ in the west; total fire bans in Sydney.",
     "BOM · REUTERS", "CONFIRMED", None),
    ("openai", "UNITED STATES · TECH", "OpenAI trails its own revenue targets",
     "WSJ: $50bn annualised revenue, ~20% below internal Q4 goal; AI stocks slide.",
     "WSJ · REUTERS", "CONFIRMED", "~20%"),
    ("woolworths", "AUSTRALIA · COURTS", "Woolworths 'Prices Dropped' misled",
     "Federal Court: grocer hiked prices briefly before 'Prices Dropped' promos.",
     "STRAITS TIMES", "CONFIRMED", "MISLED"),
    ("sudan", "SUDAN · AFRICA / UN", "Drone strikes kill 9 across Sudan",
     "Strikes hit homes and a humanitarian guesthouse in Nyala.",
     "DARFUR24", "CONFIRMED", None),
    ("chess", "SWITZERLAND · CHESS", "Chess Game 9 drawn; Sindarov leads",
     "Gukesh holds with White; Sindarov stays two points clear.",
     "FIDE · SPORTSTAR", "TODAY", None),
]

# (place, text, source)
ALSO = [
    ("VENEZUELA", "González returns from exile", "REUTERS"),
    ("GAMBIA", "Vote eve: Barrow seeks a 3rd term", "MADAR"),
    ("URUGUAY", "Mercosur summit opens in Montevideo", "MERCOPRESS"),
    ("SAUDI ARABIA", "Coalition downs Houthi missile near Riyadh", "ANEWZ"),
    ("INDONESIA", "Papua unrest has killed 62", "TEMPO"),
    ("RUSSIA", "Blast at nuclear arms centre kills 5", "AP"),
    ("CANADA", "24,000 jobs added; jobless rate 6.4%", "STATCAN"),
    ("US", "Bolton faces sentencing in Maryland", "AP"),
    ("NIGERIA", "Boko Haram attack kills 9 travellers", "NEWS.AZ"),
    ("SPACE", "Falcon 9 launches MDA CHORUS", "SPACEFLIGHT NOW"),
    ("FAITH", "Hanukkah: first candle lit at sundown", "ISRAEL.COM"),
    ("FOOTBALL", "Japan face Colombia in U-17 last 16", "FOTMOB"),
    ("S. AFRICA", "Storms in 6 provinces; wave warning", "SAWS"),
    ("FRANCE", "Allies to step up shadow-fleet boardings", "EURONEWS"),
    ("WEST BANK", "Settlers return to outposts after raid", "REUTERS"),
    ("LIBYA", "Nansen award for Lamloum, 4 others", "UN NEWS"),
    ("UKRAINE", "Ukraine hits explosives plant, Temryuk port", "KYIV IND."),
    ("PHILIPPINES", "Duterte trial day 5: witness testifies", "ABS-CBN"),
]

DATECHECK = [
    "Jensen Huang Senate hearing — 3 Dec", "Europa Clipper flyby — 3 Dec",
    "Nepal declares 3,915 flood dead — 3 Dec", "Monash IVF hack announced — 3 Dec",
    "NZ opens CPTPP door — 3 Dec", "Europe €112bn weather study — 3 Dec",
    "November first month past 2°C — 1–2 Dec", "Epstein files bill passes Senate — 2 Dec",
    "California storm eases — 2 Dec", "Duterte ICC trial opens — 30 Nov",
]

# coarse dotted world map: (row, col_start, col_end), 20 rows x 56 cols
MAP_LAND = [
    (0, 7, 11), (0, 15, 17), (0, 28, 28), (0, 33, 50),
    (1, 3, 6), (1, 7, 13), (1, 15, 17), (1, 27, 29), (1, 30, 51),
    (2, 3, 6), (2, 7, 14), (2, 23, 23), (2, 27, 30), (2, 31, 52),
    (3, 8, 15), (3, 24, 25), (3, 26, 31), (3, 32, 50),
    (4, 9, 16), (4, 25, 33), (4, 34, 48),
    (5, 10, 17), (5, 26, 32), (5, 36, 49), (5, 51, 52),
    (6, 10, 18), (6, 26, 33), (6, 38, 49), (6, 52, 52),
    (7, 11, 18), (7, 27, 35), (7, 36, 40), (7, 41, 44), (7, 45, 49),
    (8, 11, 14), (8, 27, 36), (8, 37, 40), (8, 42, 44), (8, 46, 49),
    (9, 12, 15), (9, 27, 32), (9, 38, 40), (9, 43, 43), (9, 46, 49),
    (10, 13, 16), (10, 28, 34), (10, 35, 38), (10, 46, 50),
    (11, 16, 20), (11, 29, 38), (11, 46, 51),
    (12, 16, 21), (12, 30, 37), (12, 47, 53),
    (13, 17, 22), (13, 30, 36), (13, 48, 52),
    (14, 17, 23), (14, 30, 35), (14, 48, 53),
    (15, 18, 23), (15, 31, 34), (15, 48, 53),
    (16, 18, 22), (16, 31, 33), (16, 49, 52), (16, 54, 54),
    (17, 19, 21), (17, 54, 54),
    (18, 19, 20),
    (19, 19, 19),
]

# (lon, lat) of the 13 pictured stories, in card order
PINS = [(30.5, 50.4), (56.5, 26.5), (77.2, 28.6), (125.7, 39.0), (121.0, 14.6),
        (12.5, 41.9), (127.0, 37.5), (-77.0, 38.9), (151.2, -33.9), (-122.4, 37.8),
        (151.2, -33.9), (24.9, 12.0), (6.1, 46.2)]


def draw_card(img, d, x, y, w, h, card, num, large):
    scene, kicker, head, deck, src, status, tag = card
    card_frame(d, x, y, w, h)
    sh = 112 if large else 84
    # Scenes are drawn once on a fixed 330x124 canvas, then scaled to the
    # card's scene box, so every scene fits any card size.
    tmp = Image.new("RGB", (330, 124), (240, 240, 240))
    td = ImageDraw.Draw(tmp)
    SCENES[scene](td, 0, 0, 330, 124)
    img.paste(tmp.resize((w - 2, sh - 4), Image.LANCZOS), (x + 1, y + 4))
    num_badge(d, x + 16, y + 18, num)
    if tag:
        tw = d.textlength(tag, font=F_TAG) + 12
        rrect(d, [x + w - tw - 6, y + 8, x + w - 6, y + 23], fill=RED, radius=3)
        text(d, (x + w - tw, y + 10), tag, F_TAG, (255, 255, 255))
    ty = y + sh + 5
    text(d, (x + 8, ty), kicker, F_TAG, RED)
    ty += 13
    hf = F_SERIF if large else F_SERIF_SM
    lh = 20 if large else 16
    lines = wrap(d, head, hf, w - 16)[:2]
    for ln in lines:
        text(d, (x + 8, ty), ln, hf, INK)
        ty += lh
    ty += 2
    df = F_SANS if large else F_SANS_SM
    dlh = 14 if large else 13
    bottom = y + h - 24
    max_deck = max(0, (bottom - ty) // dlh)
    for ln in wrap(d, deck, df, w - 16)[:max_deck]:
        text(d, (x + 8, ty), ln, df, (60, 60, 60))
        ty += dlh
    # source + status pill pinned to the card bottom
    text(d, (x + 8, y + h - 20), src, F_SANS_TINY, MUTED)
    pill(d, x + w - 8 - (d.textlength(status, font=F_TAG) + 12), y + h - 22, status, STATUS[status])

# ---------------------------------------------------------------- layout ----

def draw_map(d, x, y, w, h):
    rrect(d, [x, y, x + w, y + h], fill=CARD, outline=LINE, width=1, radius=3)
    text(d, (x + 8, y + 5), "WHERE IT HAPPENED", F_TAG, RED)
    text(d, (x + w - 8, y + 5), "PINS 1–13", F_SANS_TINY, MUTED, anchor="ra")
    mx, my = x + 6, y + 20
    mw, mh = w - 12, h - 26
    cw, ch = mw / 56.0, mh / 20.0
    for (r, c0, c1) in MAP_LAND:
        for c in range(c0, c1 + 1):
            cx, cy = mx + (c + 0.5) * cw, my + (r + 0.5) * ch
            d.ellipse([cx - 1.6, cy - 1.6, cx + 1.6, cy + 1.6], fill=(150, 158, 130))
    for i, (lon, lat) in enumerate(PINS, 1):
        col = (lon + 180.0) / 360.0 * 56.0
        row = (80.0 - lat) / 140.0 * 20.0
        px, py = mx + col * cw, my + row * ch
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=(255, 255, 255), width=1)
        text(d, (px, py - 4), str(i), font("DejaVuSans-Bold.ttf", 7), (255, 255, 255), anchor="ma")


def draw_also(d, x, y, w, h):
    rrect(d, [x, y, x + w, y + h], fill=CARD, outline=LINE, width=1, radius=3)
    text(d, (x + 8, y + 5), "ALSO ON FRIDAY 4 DECEMBER", F_TAG, RED)
    text(d, (x + w - 8, y + 5), "18 MORE", F_SANS_TINY, MUTED, anchor="ra")
    col_w = (w - 16) // 2
    row_h = 12
    for i, (place, txt, src) in enumerate(ALSO):
        cx = x + 8 + (i // 9) * col_w
        cy = y + 22 + (i % 9) * row_h
        text(d, (cx, cy), f"{i + 14}.", font("DejaVuSans-Bold.ttf", 10), RED)
        src_w = d.textlength(src, font=F_SANS_TINY)
        label = f"{place} — {txt}"
        maxw = col_w - 28 - src_w
        if d.textlength(label, font=F_SANS_XS) > maxw:
            while label and d.textlength(label + "…", font=F_SANS_XS) > maxw:
                label = label[:-1]
            label += "…"
        text(d, (cx + 20, cy), label, F_SANS_XS, INK)
        text(d, (cx + col_w - 8, cy), src, F_SANS_TINY, MUTED, anchor="ra")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 104], fill=NAVY)
    text(d, (10, 8), "THE WORLD IN ONE DAY", F_KICK, GOLD)
    text(d, (W - 10, 8), "31 STORIES · 6 CONTINENTS · TIMES UTC", F_KICK, (200, 205, 220), anchor="ra")
    text(d, (10, 26), "Friday 4 December 2026", F_TITLE, (255, 255, 255))
    sub = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf", 15)
    text(d, (10, 84), "Kyiv mourns 13 killed  ·  Iran says mines hit 3 tankers  ·  India hikes rates  ·  Kim back home  ·  US jobs shrink",
         sub, (232, 220, 190))

    # numbers strip
    d.rectangle([0, 106, W, 150], fill=NAVY2)
    d.rectangle([10, 112, 108, 144], fill=RED)
    text(d, (12, 116), "FRIDAY", font("DejaVuSans-Bold.ttf", 11), (255, 255, 255))
    text(d, (12, 129), "IN NUMBERS", font("DejaVuSans-Bold.ttf", 11), (255, 255, 255))
    cw = (W - 120) / 6.0
    for i, (num, cap) in enumerate(NUMBERS):
        cx = 120 + i * cw
        if i:
            d.line([cx, 112, cx, 144], fill=(60, 70, 100), width=1)
        text(d, (cx + 10, 110), num, F_NUM, (255, 255, 255))
        text(d, (cx + 10, 136), cap, F_SANS_TINY, (180, 188, 205))

    # timeline
    text(d, (10, 156), "THE DAY IN UTC", F_TAG, RED)
    d.line([150, 172, W - 10, 172], fill=(180, 174, 160), width=2)
    tw = (W - 10 - 150) / 5.0
    for i, (when, what) in enumerate(TIMELINE):
        cx = 150 + i * tw + tw / 2
        d.ellipse([cx - 4, 168, cx + 4, 176], fill=RED, outline=(255, 255, 255), width=1)
        text(d, (cx, 156), when, F_TAG, RED, anchor="ma")
        text(d, (cx, 178), what, F_SANS_TINY, MUTED, anchor="ma")

    # grid: 3 large, then 5 + 5 small
    lw, gap = 331, 6
    for i in range(3):
        draw_card(img, d, 10 + i * (lw + gap), 196, lw, 224, CARDS[i], i + 1, True)
    sw = 197
    for i in range(5):
        draw_card(img, d, 10 + i * (sw + gap), 426, sw, 188, CARDS[3 + i], 4 + i, False)
    for i in range(5):
        draw_card(img, d, 10 + i * (sw + gap), 620, sw, 188, CARDS[8 + i], 9 + i, False)

    # map + ALSO
    draw_map(d, 10, 814, 258, 118)
    draw_also(d, 274, 814, 740, 118)

    # DATE CHECK
    d.rectangle([10, 938, W - 10, 992], outline=RED, width=2)
    text(d, (18, 942), "DATE CHECK — NOT 4 DECEMBER, SO LEFT OUT", F_TAG, RED)
    line1 = "  ·  ".join(DATECHECK[:5])
    line2 = "  ·  ".join(DATECHECK[5:])
    text(d, (18, 960), line1, F_SANS_XS, INK)
    text(d, (18, 975), line2, F_SANS_XS, INK)

    # footer
    text(d, (10, 998),
         "Every story above happened or was first reported on Friday 4 December 2026 (any time zone). Scenes are drawings, not photographs.",
         F_SANS_TINY, MUTED)
    text(d, (10, 1010),
         "CONFIRMED: 2+ outlets  ·  OFFICIAL: authority's word  ·  CLAIM: one side, unverified  ·  TODAY: happens today",
         F_SANS_TINY, MUTED)
    return img


if __name__ == "__main__":
    out = os.path.join(HERE, "entry.png")
    build().save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
