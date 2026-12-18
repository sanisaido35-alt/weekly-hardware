"""2026-12-19 ニュース号（12月第3週）の図表3つ。python charts/make_charts_2026-12-19.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-19")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 Micron の四半期の売上高と粗利率
c = Chart("Micron の売上高、1年で4.7倍。粗利率は56.0%→86.7%", "四半期の売上高（億ドル）と粗利率。枠線だけの棒は会社の見通し", "Micron の決算発表（2026年12月17日）", h=760)
vbars(c, [("2025年9〜11月期\n（2026年度1Q）", 136.4, GRAY, "136億", False),
          ("2026年6〜8月期\n（2026年度4Q）", 542.3, GRAY, "542億", False),
          ("2026年9〜11月期\n（2027年度1Q）", 636.1, BLUE, "636億", False),
          ("2026年12月〜\n2027年2月期（見通し）", 680, BLUE, "680億", True)], 130, 590, 330, bar_w=170, gap=110, vmax=680)
for i, gm in enumerate(["粗利率 56.0%", "86.8%", "86.7%", "約87%"]):
    c.text((130 + 85 + i * 280, 150), gm, 26, True, ORANGE, "ma")
c.save(p("fig1_micron_quarterly.png"))

# 図2 Micron の事業部門別の売上高（1年前と今期）
c = Chart("Micron の売上は、すべての部門で3倍以上に", "事業部門別の四半期の売上高（億ドル）。灰色が1年前、青が2026年9〜11月期", "Micron の決算発表（2026年12月17日）。2025年9〜11月期と2026年9〜11月期", h=820)
rows = [("コアデータセンター", 23.8, 208.9, "8.8倍"), ("クラウドメモリ", 52.8, 209.1, "4.0倍"),
        ("スマホ・PC", 42.6, 134.9, "3.2倍"), ("車載・組み込み", 17.2, 83.2, "4.8倍")]
y = 160
for label, a, b, k in rows:
    c.text((300, y + 50), label, 28, False, INK, "rm")
    for j, (v, col) in enumerate([(a, GRAY), (b, BLUE)]):
        L = max(4, 640 * v / 209.1)
        yy = y + j * 52
        c.d.rounded_rectangle([320, yy, 320 + L, yy + 44], radius=4, fill=col)
        c.text((320 + L + 12, yy + 22), f"{v:.1f}億" + (f"（{k}）" if j else ""), 24, j == 1, INK, "lm")
    y += 140
c.save(p("fig2_micron_units.png"))

# 図3 テキサスの半導体投資
c = Chart("Samsung、テキサス投資を370億ドル超→最大1,330億ドルに", "テキサス州での半導体の投資額（億ドル）", "Samsung Electronics の発表（2026年12月16日）、テキサス州知事室（12月15日）、Korea Times")
hbars(c, [("Samsung（これまで）", 370, GRAY, "370億超"),
          ("Samsung（今回）", 1330, BLUE, "最大1,330億"),
          ("TSMC（ブラゾス郡）", 226, GRAY, "226億")], 60, 200, 560, bar_h=70, gap=50, label_w=380)
c.text((60, 560), "Samsung の増額のうち約750億ドルは、テーラーに建てる3つの新しい工場。時期と生産能力は示していない", 22, False, INK2)
c.save(p("fig3_texas.png"))
