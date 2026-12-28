"""2026-12-28 ニュース号の図表2つ。python charts/make_charts_2026-12-28.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-28")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 成立したあとの日程（縦の年表）
c = Chart("規制する装置の一覧は、成立から90日以内",
          "半導体の輸出規制法が2027年1月1日に成立した場合の期限（筆者の計算）",
          "S.6088 の本文", h=720)
rows = [("成立した日", "1月1日", "最上位の AI 半導体は、中国への輸出の申請を必ず却下", BLUE),
        ("90日以内", "4月1日まで", "規制する装置と、対象にする中国の工場の一覧をつくる", ORANGE),
        ("150日以内", "5月31日まで", "米国製の装置を規制。日本・オランダの規制が足りるか判断", BLUE),
        ("最長240日", "8月29日まで", "150日の期限を1度だけ延ばした場合", LIGHTBLUE)]
y0, step = 200, 122
c.d.line([400, y0, 400, y0 + step * 3], fill=BASE, width=6)
for i, (a, b, t, col) in enumerate(rows):
    y = y0 + i * step
    c.d.ellipse([384, y - 16, 416, y + 16], fill=col, outline=SURF, width=3)
    c.text((360, y - 18), a, 32, True, INK, "rm")
    c.text((360, y + 22), b, 24, False, INK2, "rm")
    c.text((446, y), t, 28, False, INK, "lm")
c.save(p("fig1_schedule.png"))

# 図2 HBM の出荷量の割合
c = Chart("2027年は Samsung が SK hynix を抜く予測",
          "HBM の世界の出荷量に占める割合（%）。2026年、2027年とも予測",
          "Counterpoint Research（2026年12月21日）", h=640)
data = [("SK hynix", 46, 37), ("Samsung", 31, 40), ("Micron", 22, 23)]
base, H, vmax = 490, 290, 46
c.d.rounded_rectangle([860, 150, 888, 178], radius=4, fill=GRAY)
c.text((900, 164), "2026年", 26, False, INK2, "lm")
c.d.rounded_rectangle([1030, 150, 1058, 178], radius=4, fill=BLUE)
c.text((1070, 164), "2027年", 26, False, INK2, "lm")
c.d.line([80, base, 1200, base], fill=BASE, width=2)
for i, (n, a, b) in enumerate(data):
    x = 140 + i * 370
    for j, (v, col) in enumerate([(a, GRAY), (b, BLUE)]):
        x1 = x + j * 128
        h = H * v / vmax
        c.d.rounded_rectangle([x1, base - h, x1 + 120, base], radius=4, fill=col)
        c.text((x1 + 60, base - h - 10), f"{v}%", 30, True, INK, "md")
    c.text((x + 124, base + 18), n, 28, True, INK, "ma")
c.save(p("fig2_hbm_share.png"))
