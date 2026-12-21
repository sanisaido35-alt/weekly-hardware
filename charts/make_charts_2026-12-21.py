"""2026-12-21 ニュース号（12月第4週）の図表2つ。python charts/make_charts_2026-12-21.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-21")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 輸出規制の法案が上院を通るまで（年表）
c = Chart("輸出規制3法案、国防権限法から切り離して上院を通過", "出来事の順番（2026年12月、米国の日付）", "CNBC（12月20日）、The Next Web（12月20日）", h=700)
steps = [("12月", "国防権限法が下院で\n3度否決", "3法案はこの中に\n入っていた", GRAY),
         ("12月20日未明", "上院が3法案を\n全会一致で可決", "切り離して S.6088 に。\nBLADE Act なども含む", BLUE),
         ("早ければ12月21日", "下院で採決の\n見通し", "3分の2の賛成が要る", LIGHTBLUE)]
x = 60
bw, gap = 360, 50
for i, (when, what, note, col) in enumerate(steps):
    c.text((x + bw / 2, 175), when, 28, True, INK2, "ma")
    c.d.rounded_rectangle([x, 225, x + bw, 395], radius=10, fill=col)
    for j, line in enumerate(what.split("\n")):
        c.text((x + bw / 2, 265 + j * 46), line, 32, True, "#ffffff" if col == BLUE else INK, "ma")
    for j, line in enumerate(note.split("\n")):
        c.text((x + bw / 2, 425 + j * 36), line, 24, False, INK2, "ma")
    if i < len(steps) - 1:
        ax = x + bw + 8
        c.d.polygon([(ax, 290), (ax + gap - 16, 310), (ax, 330)], fill=BASE)
    x += bw + gap
c.text((60, 545), "3法案：AI Overwatch Act（高性能 AI 半導体の輸出禁止）、Chip Security Act（置き場所の確認）、", 24, False, INK)
c.text((60, 585), "MATCH Act（敵対国の企業への製造装置の販売禁止。同盟国にも同じ規制を求める）", 24, False, INK)
c.save(p("fig1_export_bills.png"))

# 図2 Nvidia の中国・香港向けの売上高
c = Chart("Nvidia の中国・香港向け売上、1年で3.7倍の110.5億ドル", "中国・香港に本社がある顧客からの四半期の売上高（億ドル）", "Reuters（CNBC が配信、2026年12月15日）が伝えた Nvidia の決算の数字", h=700)
vbars(c, [("2025年8〜10月期", 29.7, GRAY, "29.7億", False),
          ("2026年8〜10月期", 110.5, BLUE, "110.5億", False)], 330, 560, 340, bar_w=200, gap=220, vmax=110.5)
c.save(p("fig2_nvidia_china.png"))
