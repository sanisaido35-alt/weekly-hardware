"""2026-12-31 精製銅の関税の速報の図表3つ。"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *
OUT = os.path.join(os.path.dirname(__file__), "2026-12-31-copper"); os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

c = Chart("今回の関税は、部品になる前の「材料」にかかる", "銅が部品になるまでの流れと、米国が輸入にかける追加の関税",
          "大統領布告と付属書、Securities.io", h=560)
items = [("鉱石", "山から掘り出す", "今回の対象外", GRAY, INK), ("精製銅", "純度を高めたかたまり", "2027年1月1日 15%\n2028年1月1日 30%", ORANGE, "#ffffff"),
         ("電線・銅管など", "精製銅を加工する", "2025年8月に\n50%で開始", BLUE, "#ffffff")]
x = 60
for i, (n, r, t, col, fg) in enumerate(items):
    c.d.rounded_rectangle([x, 180, x + 320, 330], radius=8, fill=col)
    c.text((x + 160, 235), n, 36, True, fg, "mm"); c.text((x + 160, 288), r, 24, False, fg, "mm")
    for j, l in enumerate(t.split("\n")): c.text((x + 160, 370 + j * 42), l, 30, True, INK, "mm")
    if i < 2: c.d.polygon([(x + 345, 235), (x + 345, 275), (x + 380, 255)], fill=INK2)
    x += 405
c.save(p("fig1_scope.png"))

c = Chart("米国の精製銅の輸入は、2025年に約1.9倍へ", "米国が1年間に輸入した精製銅の量（万トン）。2025年は推計", "米地質調査所（2026年2月）", h=680)
vbars(c, [("2021年", 91.9, GRAY, "91.9", False), ("2022年", 73.2, GRAY, "73.2", False), ("2023年", 77.1, GRAY, "77.1", False),
          ("2024年", 90.3, GRAY, "90.3", False), ("2025年", 170, ORANGE, "170", False)], 170, 550, 340, bar_w=130, gap=80)
c.save(p("fig2_imports.png"))

c = Chart("銅の代金は、データセンターの建設費の約3%", "電力1メガワットあたり（万ドル）。建設費は世界平均で、AI 向けの機器などを除く。銅は27トン", "JLL、BHP、Investing.com をもとに計算", h=480)
hbars(c, [("建設費の平均（2026年）", 1130, GRAY, "1,130"), ("銅の代金", 34.9, ORANGE, "約35"), ("銅が15%上がった分", 5.2, ORANGE, "約5")], 60, 170, 640, bar_h=56, gap=30, label_w=360)
c.save(p("fig3_datacenter.png"))
