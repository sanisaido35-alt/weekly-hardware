"""2026-12-29 ニュース号の図表3つ。python charts/make_charts_2026-12-29.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-29")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 外れて変わること・変わらないこと
c = Chart("主に変わるのは、国防総省の調達",
          "CXMT をめぐる米国の決まり。軍事企業リストから外れる前と後",
          "連邦官報、2024年度国防権限法805条、Holland & Knight、Wiley、CASRAI、9to5Mac", h=720)
c.text((775, 150), "外れる前", 26, True, INK2, "ma")
c.text((1070, 150), "外れた後", 26, True, INK2, "ma")
rows = [("国防総省が CXMT と直接契約", "禁止", "禁止が外れる", BLUE),
        ("国防総省が他社から CXMT 製品を購入*", "2027年6月から禁止", "禁止が外れる", BLUE),
        ("米国の民間企業が CXMT から購入", "禁止ではない", "同じ", None),
        ("半導体の技術や装置の輸出規制", "あり", "同じ", None),
        ("米政府が CXMT 入り製品を購入", "2027年12月から禁止", "同じ", None)]
for i, (l, x, y, col) in enumerate(rows):
    y0 = 196 + i * 86
    c.d.line([60, y0, 1220, y0], fill=GRID, width=2)
    c.text((60, y0 + 43), l, 26, True, INK, "lm")
    c.text((775, y0 + 43), x, 26, False, INK, "mm")
    if col:
        c.d.rounded_rectangle([950, y0 + 12, 1190, y0 + 74], radius=6, fill=col)
    c.text((1070, y0 + 43), y, 26, bool(col), "#ffffff" if col else INK2, "mm")
c.text((1220, 634), "*部品として入ったものは、もともと対象外", 22, False, INK2, "ra")
c.save(p("fig1_rules.png"))

# 図2 DRAM の売上の割合
c = Chart("CXMT の割合は1年で5%から9%に",
          "DRAM の世界の売上に占める割合（%）。各年の7〜9月期",
          "Counterpoint Research（2026年12月10日公開の表）", h=640)
data = [("Samsung", 33, 38), ("SK hynix", 33, 29), ("Micron", 26, 21), ("CXMT", 5, 9)]
base, H, vmax = 490, 290, 38
c.d.rounded_rectangle([860, 150, 888, 178], radius=4, fill=GRAY)
c.text((900, 164), "2025年", 26, False, INK2, "lm")
c.d.rounded_rectangle([1030, 150, 1058, 178], radius=4, fill=BLUE)
c.text((1070, 164), "2026年", 26, False, INK2, "lm")
c.d.line([80, base, 1200, base], fill=BASE, width=2)
for i, (n, a, b) in enumerate(data):
    x = 110 + i * 280
    for j, (v, col) in enumerate([(a, GRAY), (b, ORANGE if n == "CXMT" else BLUE)]):
        x1 = x + j * 108
        h = H * v / vmax
        c.d.rounded_rectangle([x1, base - h, x1 + 100, base], radius=4, fill=col)
        c.text((x1 + 50, base - h - 10), f"{v}%", 28, True, INK, "md")
    c.text((x + 104, base + 18), n, 28, True, INK, "ma")
c.save(p("fig2_dram_share.png"))

# 図3 Xpeng の売上の内訳
c = Chart("Xpeng の売上の約9割は車の販売",
          "2026年7〜9月期の売上。「サービスなど」は技術開発の受託や排出枠の売買を含む",
          "Xpeng の決算発表（2026年11月16日）", h=430)
rows = [("車の販売", 216.3, BLUE, "216.3億元"),
        ("サービスなど", 26.5, ORANGE, "26.5億元")]
hbars(c, rows, 60, 170, 760, bar_h=64, gap=36, label_w=220)
c.save(p("fig3_xpeng.png"))
