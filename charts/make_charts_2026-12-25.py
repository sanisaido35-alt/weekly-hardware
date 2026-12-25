"""2026-12-25 ニュース号の図表2つ。python charts/make_charts_2026-12-25.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *
from datetime import date

OUT = os.path.join(os.path.dirname(__file__), "2026-12-25")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 日程
c = Chart("日本の装置への判断、期限は5月末。延長で8月末",
          "2027年1月1日に成立したとして数えた日程（筆者の計算）",
          "S.6088 の本文、AP（2026年12月24日）", h=620)
d0, d1 = date(2027, 1, 1), date(2027, 9, 10)
X0, X1, Y = 110, 1190, 330
px = lambda d: X0 + (X1 - X0) * (d - d0).days / (d1 - d0).days
c.d.line([X0, Y, X1, Y], fill=BASE, width=6)
c.d.line([px(d0), Y, px(date(2027, 5, 31)), Y], fill=BLUE, width=14)
c.d.line([px(date(2027, 5, 31)), Y, px(date(2027, 8, 29)), Y], fill=LIGHTBLUE, width=14)
def mark(d, col, day, lines, up):
    x = px(d)
    c.d.ellipse([x - 15, Y - 15, x + 15, Y + 15], fill=col, outline=SURF, width=3)
    y = Y - 132 if up else Y + 40
    a = "la" if d == d0 else "ma"
    xx = x - 40 if d == d0 else x
    c.text((xx, y), day, 32, True, INK, a)
    for i, l in enumerate(lines):
        c.text((xx, y + 42 + i * 32), l, 24, False, INK2, a)
mark(d0, BLUE, "1月1日", ["成立（仮定）"], True)
mark(date(2027, 5, 31), BLUE, "5月31日", ["150日の期限"], True)
mark(date(2027, 7, 10), ORANGE, "7月10日", ["米中の貿易休戦の期限"], False)
mark(date(2027, 8, 29), BLUE, "8月29日", ["延長した場合の期限", "（最長240日）"], True)
c.text((60, 510), "成立が早まれば、5月31日と8月29日の期限も、その日数だけ早まる", 22, False, INK2)
c.save(p("fig1_timeline.png"))

# 図2 SK hynix
c = Chart("100億ドルの出資は、四半期の営業利益の約16%",
          "SK hynix の金額（兆ウォン）",
          "SK hynix（2026年10月28日）、Korea JoongAng Daily（12月24日）", h=620)
hbars(c, [("2026年の株主還元（計画）", 100, GRAY, "約100"),
          ("純現金（9月末）", 98.7, GRAY, "98.7"),
          ("営業利益（7〜9月期）", 83.3, GRAY, "83.3"),
          ("今回のファンドへの出資", 13.4, BLUE, "約13.4")],
      40, 180, 640, bar_h=56, gap=30, vmax=100, label_w=400)
c.text((60, 530), "純現金は、現金から借入金を引いた額。1兆ウォン＝約1,210億円", 22, False, INK2)
c.save(p("fig2_skhynix.png"))
