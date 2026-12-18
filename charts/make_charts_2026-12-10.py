"""2026-12-10 分析号（メモリの好況）の図表6つ。python charts/make_charts_2026-12-10.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-10")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 メモリの比率の推移
c = Chart("半導体市場に占めるメモリの割合", "世界の半導体売上高に占めるメモリの割合（年は抜粋）。枠だけの棒は予測", "SIA（WSTS の集計）の各年の発表、WSTS（2026年12月1日）。割合は両者の数字から計算", h=720)
vbars(c, [("2017年", 30.1, GRAY, "30.1%", False), ("2018年", 33.7, GRAY, "33.7%", False),
          ("2019年", 25.8, GRAY, "25.8%", False), ("2021年", 27.7, GRAY, "27.7%", False),
          ("2023年", 17.5, GRAY, "17.5%", False), ("2025年", 28.9, GRAY, "28.9%", False),
          ("2026年\n（予測）", 56.7, BLUE, "56.7%", True), ("2027年\n（予測）", 59.1, BLUE, "59.1%", True)],
      90, 580, 380, bar_w=110, gap=40, vmax=60)
c.save(p("fig1_memory_share.png"))

# 図2 2017〜2019年と2025〜2027年のメモリ売上の伸び率
c = Chart("メモリ売上の前年比：前の好況は、伸びが鈍った翌年に減った", "左は2017〜2019年の実績、右は2026〜2027年（2027年は予測）", "SIA（WSTS の集計）の2017〜2019年の発表、WSTS（2026年12月1日）", h=760)
yb, ph, vmax = 470, 300, 345
def gbar(x, label, v, col, vt, hatch=False):
    H = ph * abs(v) / vmax
    box = [x, yb - H, x + 130, yb] if v >= 0 else [x, yb, x + 130, yb + H]
    if hatch:
        c.d.rounded_rectangle(box, radius=4, outline=col, width=4, fill=SURF)
    else:
        c.d.rounded_rectangle(box, radius=4, fill=col)
    if v >= 0:
        c.text((x + 65, yb - H - 12), vt, 28, True, INK, "md")
        c.text((x + 65, yb + 16), label, 24, False, INK2, "ma")
    else:
        c.text((x + 65, yb + H + 12), vt, 28, True, ORANGE, "ma")
        c.text((x + 65, yb - 16), label, 24, False, INK2, "md")
c.d.line([70, yb, 1220, yb], fill=BASE, width=2)
gbar(110, "2017年", 61.5, GRAY, "+61.5%")
gbar(290, "2018年", 27.4, GRAY, "+27.4%")
gbar(470, "2019年", -32.6, ORANGE, "−32.6%")
c.d.line([660, 170, 660, 650], fill=GRID, width=2)
gbar(760, "2026年（予測）", 344.8, BLUE, "+344.8%", True)
gbar(1000, "2027年（予測）", 50.0, BLUE, "+50%", True)
c.save(p("fig2_growth.png"))

# 図3 過去のメモリ不況の落ち込み
c = Chart("過去のメモリ不況：売上は1年で3〜7割減った", "好況の翌年の売上の前年比。1985〜2001年は DRAM、2019・2023年はメモリ全体", "1985・1996・2001年は Dataquest（2001年は同年10月の予測）、2019・2023年は SIA", h=760)
hbars(c, [("1985年（DRAM）", 55.1, GRAY, "−55.1%"),
          ("1996年（DRAM）", 40, GRAY, "約−40%"),
          ("2001年（DRAM）", 67, GRAY, "約−67%（予測）"),
          ("2019年（メモリ）", 32.6, ORANGE, "−32.6%"),
          ("2023年（メモリ）", 28.9, GRAY, "約−29%")], 60, 180, 560, bar_h=60, gap=40, vmax=70, label_w=330)
c.save(p("fig3_busts.png"))

# 図4 SK hynix の営業利益率
c = Chart("SK hynix の営業利益率は、前の好況の頂点を上回る", "四半期の営業利益 ÷ 売上高", "SK hynix の決算発表（2018年10月、2026年10月）、The Register、Korea Times", h=700)
vbars(c, [("2018年\n7〜9月期", 57, GRAY, "57%", False), ("2025年\n7〜9月期", 47, GRAY, "47%", False),
          ("2026年\n4〜6月期", 76, GRAY, "76%", False), ("2026年\n7〜9月期", 80, BLUE, "約80%", False)],
      170, 540, 340, bar_w=160, gap=110, vmax=85)
c.save(p("fig4_skhynix_margin.png"))

# 図5 DRAM の契約価格の見通し（TrendForce）
ev = [("2026年10〜12月", "前期比 10〜15%上がる見込み", GRAY),
      ("2027年1〜3月", "前期比 3〜8%。上がり幅が縮む", GRAY),
      ("2027年後半", "横ばいになる可能性", GRAY),
      ("2027年10〜12月", "弱気の場合：ここで下がり始める", ORANGE),
      ("2028年1〜3月", "基本の場合：全製品で下がり始める", BLUE)]
c = Chart("DRAM の契約価格：上がり幅が縮み、2028年に下がる見通し", "汎用 DRAM の契約価格についての TrendForce の見通し（2026年11月27日）", "TrendForce（2026年11月27日）。四半期ごとの率は EE Times Japan の報道", h=60 + 120 + len(ev) * 84 + 90)
y = 175
c.d.line([300, y + 20, 300, y + 20 + (len(ev) - 1) * 84], fill=BASE, width=3)
for d, s, col in ev:
    c.text((270, y + 20), d, 26, True, INK, "rm")
    c.d.ellipse([290, y + 10, 310, y + 30], fill=col)
    c.text((335, y + 20), s, 26, col != GRAY, INK, "lm")
    y += 84
c.save(p("fig5_trendforce.png"))

# 図6 供給が増える要因
c = Chart("2027〜2028年に供給を増やす動き", "Micron の設備投資（2027年度上半期は2026年9月〜2027年2月）と、中国 CXMT のシェア", "Micron の決算説明（2026年9月30日、Zacks）、野村證券の見通し（Tom's Hardware）", h=700)
c.text((60, 170), "Micron の設備投資", 28, True, INK)
hbars(c, [("2026年度（通期）", 273.7, GRAY, "273.7億ドル"),
          ("2027年度（上半期）", 250, BLUE, "約250億ドル")], 60, 220, 520, bar_h=56, gap=30, vmax=300, label_w=330)
c.text((60, 420), "CXMT の世界の DRAM 生産に占めるシェア", 28, True, INK)
hbars(c, [("現在", 10, GRAY, "約10%"),
          ("2028年末（予測）", 18, BLUE, "18%")], 60, 470, 520, bar_h=56, gap=30, vmax=30, label_w=330)
c.save(p("fig6_supply.png"))

# 図7 2018〜2019年の DRAM 契約価格（前期比）
c = Chart("2018年：上がり幅が1〜2%の小幅になった翌期に下がった", "DRAM 契約価格の前期比。2019年1〜3月期は2018年12月時点の PC 向けの予測", "TrendForce（2018年8月16日、10月9日、12月4日の発表）", h=740)
yb, ph, vmax = 380, 200, 12
c.d.line([70, yb, 1220, yb], fill=BASE, width=2)
def qb(x, label, v, col, vt, hatch=False):
    H = ph * abs(v) / vmax
    box = [x, yb - H, x + 200, yb] if v >= 0 else [x, yb, x + 200, yb + H]
    if hatch:
        c.d.rounded_rectangle(box, radius=4, outline=col, width=4, fill=SURF)
    else:
        c.d.rounded_rectangle(box, radius=4, fill=col)
    if v >= 0:
        c.text((x + 100, yb - H - 12), vt, 28, True, INK, "md")
        c.text((x + 100, yb + 16), label, 24, False, INK2, "ma")
    else:
        c.text((x + 100, yb + H + 12), vt, 28, True, ORANGE, "ma")
        c.text((x + 100, yb - 16), label, 24, False, INK2, "md")
qb(150, "2018年7〜9月期", 1.5, GRAY, "+1〜2%")
qb(530, "2018年10〜12月期", -8, ORANGE, "約−8%")
qb(910, "2019年1〜3月期（予測）", -10, ORANGE, "PC向け −10%超", True)
c.save(p("fig7_2018_prices.png"))
