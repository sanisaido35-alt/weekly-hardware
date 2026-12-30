"""2026-12-30 ニュース号の図表3つ。python charts/make_charts_2026-12-30.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-30")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 製品ごとの向き
c = Chart("NAND は値下がり、DRAM は値上がり",
          "2027年1〜3月期の取引価格の予測。前の3か月と比べた向き（主な製品）",
          "TrendForce（2026年12月29日）。DRAM 全体は AI 半導体用の高速メモリ（HBM）を除く", h=700)
cols = [(60, "DRAM（作業用のメモリ）", "全体で3〜8%の値上がり", ORANGE,
         [("サーバー向け", "上がる"), ("スマートフォン向け", "上がる"), ("パソコン向け", "少し上がる"), ("家電など向け", "横ばい")]),
        (660, "NAND（保存用のメモリ）", "全体で3〜8%の値下がり", BLUE,
         [("データセンター向け SSD", "横ばい"), ("パソコン向け SSD", "下がる"), ("スマートフォンなど向け", "下がる"), ("加工前のウエハー", "最も下がる")])]
for x, name, tot, col, rows in cols:
    c.text((x, 160), name, 30, True)
    c.d.rounded_rectangle([x, 212, x + 560, 280], radius=6, fill=col)
    c.text((x + 280, 246), tot, 30, True, "#ffffff", "mm")
    for i, (a, b) in enumerate(rows):
        y = 300 + i * 80
        c.text((x + 8, y + 40), a, 28, False, INK, "lm")
        c.text((x + 552, y + 40), b, 28, True, INK2 if b == "横ばい" else col, "rm")
        c.d.line([x, y + 80, x + 560, y + 80], fill=GRID, width=2)
c.save(p("fig1_products.png"))

# 図2 NAND の四半期ごとの予測（幅の真ん中を棒の長さに）
c = Chart("NAND は値上がりから値下がりに転じる予測",
          "NAND の取引価格。前の3か月と比べた変化の予測（棒の長さは幅の真ん中）",
          "TrendForce の各時点の予測。2026年10〜12月期は11月に下方修正した値", h=700)
data = [("2026年\n4〜6月期", 70, 75), ("7〜9月期", 10, 15), ("10〜12月期", 8, 13), ("2027年\n1〜3月期", -8, -3)]
base, k = 500, 4.0
for i, (l, a, b) in enumerate(data):
    x = 150 + i * 270
    m = (a + b) / 2
    y1 = base - m * k
    c.d.rectangle([x, min(base, y1), x + 150, max(base, y1)], fill=ORANGE if m > 0 else BLUE)
    t = f"+{a}〜{b}%" if m > 0 else "−3〜8%"
    c.text((x + 75, y1 - 12 if m > 0 else base - 12), t, 30, True, INK, "md")
    for j, s in enumerate(l.split("\n")):
        c.text((x + 75, 548 + j * 34), s, 26, False, INK2, "ma")
c.d.line([110, base, 1180, base], fill=BASE, width=2)
c.save(p("fig2_nand.png"))

# 図3 調達額
c = Chart("Robbyant の調達額は米国の競争相手の約6割",
          "ロボットの AI をつくる会社の調達額。上2本が Robbyant（1元＝24.3円、1ドル＝162.7円で換算）",
          "Business Upturn、Silicon Report、Modern Robotics & A.I.。*は報道による金額", h=520)
rows = [("8月の1回目の目標*", 365, GRAY, "約365億円"),
        ("Robbyant 12月", 1460, BLUE, "約1,460億円"),
        ("Physical Intelligence*", 2440, GRAY, "約2,440億円")]
hbars(c, rows, 60, 165, 590, bar_h=64, gap=36, label_w=350)
c.save(p("fig3_funding.png"))
