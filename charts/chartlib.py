"""週刊ハードウェアの図表を PIL で描く小さな道具。横1280px、明るい面、強調は青1色。
使い方は make_charts_*.py を見る。
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = 1280
F = "C:/Windows/Fonts/"
SURF, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
GRID, BASE = "#e1e0d9", "#c3c2b7"
BLUE, ORANGE, GRAY, LIGHTBLUE = "#2a78d6", "#eb6834", "#c3c2b7", "#9ec5f4"


def font(size, bold=False):
    return ImageFont.truetype(F + ("BIZ-UDGothicB.ttc" if bold else "BIZ-UDGothicR.ttc"), size)


class Chart:
    def __init__(self, title, sub, source, h=720):
        self.h = h
        self.im = Image.new("RGB", (W, h), SURF)
        self.d = ImageDraw.Draw(self.im)
        self.d.text((60, 40), title, font=font(40, True), fill=INK)
        if sub:
            self.d.text((60, 96), sub, font=font(26), fill=INK2)
        self.d.text((60, h - 50), "出典：" + source, font=font(22), fill=MUTED)

    def text(self, xy, s, size=26, bold=False, fill=INK, anchor="la"):
        self.d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor)

    def save(self, path):
        self.im.save(path)
        print(path)


def hbars(c, rows, x0, y0, width, bar_h=56, gap=34, vmax=None, fmt="{:,}", label_w=300):
    """rows: [(label, value, color, value_text or None)]"""
    vmax = vmax or max(r[1] for r in rows)
    y = y0
    for label, v, col, vt in rows:
        c.text((x0 + label_w - 16, y + bar_h / 2), label, 28, False, INK, "rm")
        L = max(4, width * v / vmax)
        c.d.rounded_rectangle([x0 + label_w, y, x0 + label_w + L, y + bar_h], radius=4, fill=col)
        c.text((x0 + label_w + L + 14, y + bar_h / 2), vt or fmt.format(v), 28, True, INK, "lm")
        y += bar_h + gap
    return y


def vbars(c, rows, x0, y_base, plot_h, bar_w=120, gap=70, vmax=None):
    """rows: [(label, value, color, value_text, hatch(bool))]"""
    vmax = vmax or max(r[1] for r in rows)
    c.d.line([x0 - 20, y_base, x0 + len(rows) * (bar_w + gap), y_base], fill=BASE, width=2)
    x = x0
    for label, v, col, vt, hatch in rows:
        H = plot_h * v / vmax
        box = [x, y_base - H, x + bar_w, y_base]
        if hatch:  # 実績でない値：枠線だけの棒
            c.d.rounded_rectangle(box, radius=4, outline=col, width=4, fill=SURF)
        else:
            c.d.rounded_rectangle(box, radius=4, fill=col)
        c.text((x + bar_w / 2, y_base - H - 12), vt, 28, True, INK, "md")
        for i, line in enumerate(label.split("\n")):
            c.text((x + bar_w / 2, y_base + 16 + i * 32), line, 24, False, INK2, "ma")
        x += bar_w + gap


def donut(c, parts, cx, cy, r, ring=90):
    """parts: [(value, color)] clockwise from 12 o'clock, 2px surface gaps"""
    tot = sum(p[0] for p in parts)
    a = -90
    for v, col in parts:
        sweep = 360 * v / tot
        c.d.pieslice([cx - r, cy - r, cx + r, cy + r], a, a + sweep, fill=col)
        a += sweep
    a = -90
    for v, col in parts:
        rad = math.radians(a)
        c.d.line([cx, cy, cx + r * math.cos(rad), cy + r * math.sin(rad)], fill=SURF, width=4)
        a += 360 * v / tot
    c.d.ellipse([cx - r + ring, cy - r + ring, cx + r - ring, cy + r - ring], fill=SURF)
