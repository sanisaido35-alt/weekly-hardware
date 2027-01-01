"""2027-01-01 ニュース号の図表3つ。python charts/make_charts_2027-01-01.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2027-01-01")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 輸出額（半導体／それ以外＝全体−半導体）
c = Chart("韓国の半導体輸出は1年で約3倍、ほかの品目は約1.2倍",
          "1年間の輸出額（ドル）。「半導体以外」は、輸出全体から半導体を引いた額",
          "韓国産業通商部の発表（inews24）をもとに作成", h=640)
y = 160
for name, rows in [("半導体", [("2025年", 1734, GRAY, "1,734億"), ("2026年", 5342, BLUE, "5,342億")]),
                   ("半導体以外", [("2025年", 5359, GRAY, "5,359億"), ("2026年", 6589, BLUE, "6,589億")])]:
    c.text((60, y), name, 28, True)
    hbars(c, rows, 60, y + 46, 860, bar_h=52, gap=14, vmax=6589, label_w=150)
    y += 210
c.save(p("fig1_exports.png"))

# 図2 DDR5 16Gb の取引価格
c = Chart("DDR5 のチップは、12月に51ドルから46ドルへ下がった",
          "DDR5（16ギガビット）1個の、大口の取引価格の平均（ドル）",
          "韓国産業通商部の発表（inews24）、DRAMeXchange（CWN）", h=680)
vbars(c, [("2025年\n", 7.7, GRAY, "7.7", False),
          ("2026年\n1〜3月の平均", 29.8, GRAY, "29.8", False),
          ("2026年\n11月", 51, GRAY, "51", False),
          ("2026年\n12月", 46, BLUE, "46", False)], 150, 530, 330, bar_w=150, gap=110)
c.save(p("fig2_ddr5.png"))

# 図3 新しい工場の基板が増える時期
c = Chart("基板の新しい設備が動くのは、早くて2027年4〜6月",
          "設備を増やした分が加わる時期（計画と報道）",
          "Nvidia の発表（2026年10月21日）、韓国経済新聞（12月31日）、Samsung Electro-Mechanics（9月29日）", h=680)
X0, X1 = 440, 1220
pos = lambda t: X0 + (X1 - X0) * (t - 2027) / 3.0
for yr in (2027, 2028, 2029, 2030):
    c.d.line([pos(yr), 200, pos(yr), 550], fill=GRID, width=3)
    if yr < 2030:
        c.text((pos(yr + 0.5), 186), f"{yr}年", 28, True, INK2, "md")
for i, (n1, n2, a, b, col, t) in enumerate([
    ("Unimicron", "台湾", 2027.25, 2030.0, BLUE, "4〜6月から、2028年半ばに全開"),
    ("イビデン", "日本・大野", 2028.0, 2030.0, BLUE, "1〜3月から、今の3倍を目指す"),
    ("Samsung Electro-Mechanics", "韓国・世宗と釜山", 2029.0, 2030.0, ORANGE, "今回の新工場。2029年（報道）")]):
    y = 222 + i * 110
    c.text((60, y + 4), n1, 26, True)
    c.text((60, y + 40), n2, 24, False, INK2)
    c.d.rounded_rectangle([pos(a), y, pos(b), y + 36], radius=6, fill=col)
    c.text((min(pos(a), X1 - c.d.textlength(t, font=font(24))), y + 44), t, 24, False, INK)
c.text((60, 576), "Samsung は、今ある工場と、9月に決めた世宗の増設（2028年9月に量産開始）が先に動く", 24, False, INK2)
c.save(p("fig3_timeline.png"))
