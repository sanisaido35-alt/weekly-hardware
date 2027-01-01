"""2027-01-03 分析号（2027年の展望）の図表5つ。python charts/make_charts_2027-01-03.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2027-01-03")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 一覧
c = Chart("2027年は半導体も電力も足りず、2028年は電力不足が広がる", "4つの分野の現状、課題、2027年の見通し",
          "本文で引いた各社の資料をもとに作成", h=860)
xs = [60, 260, 580, 900]
for x, t in zip(xs[1:], ["現状", "課題", "2027年の見通し"]):
    c.text((x, 156), t, 28, True, INK2)
rows = [("AI", ["米4社の設備投資は", "2026年に7,330億ドル"], ["借金に頼る割合が", "9%から約32%へ"], ["5社の設備投資は", "1兆ドル超へ"]),
        ("半導体", ["市場は2026年に前の", "年の約2.3倍の見込み"], ["AI 向けのメモリを", "すぐには増やせない"], ["AI 向けのメモリは", "足りないまま"]),
        ("データ\nセンター", ["米国の計画は", "今ある規模の約6倍"], ["地元の反対。22州が", "新しく制限や条件"], ["増える量の予測は", "大きく割れている"]),
        ("電力", ["大型発電機の注文は", "3年分を超える"], ["米国の送電網の計画も", "半分近くが遅れ"], ["足りないが、大きく", "広がるのは2028年"])]
y = 204
for name, *cols in rows:
    c.d.line([60, y, 1220, y], fill=GRID, width=2)
    for i, l in enumerate(name.split("\n")):
        c.text((60, y + (36 if "\n" in name else 54) + i * 38), l, 32, True, BLUE)
    for j, (x, ls) in enumerate(zip(xs[1:], cols)):
        for i, l in enumerate(ls):
            c.text((x, y + 38 + i * 38), l, 27, j == 2, INK)
    y += 146
c.save(p("fig1_summary.png"))

# 図2 KKR
c = Chart("米国のハイテク投資の伸びは、2028年に半分近くまで鈍る予測",
          "ソフトや計算機、データセンターなどへの投資が前の年より増える割合（物価の影響を除く）",
          "KKR「Outlook for 2027」。2026年以降は予測", h=660)
vbars(c, [("2024年", 6.1, GRAY, "6.1%", False), ("2025年", 14.9, GRAY, "14.9%", False),
          ("2026年\n（予測）", 14.4, BLUE, "14.4%", False), ("2027年\n（予測）", 12.3, BLUE, "12.3%", False),
          ("2028年\n（予測）", 6.5, BLUE, "6.5%", False)], 130, 510, 300, bar_w=140, gap=85)
c.save(p("fig2_growth.png"))

# 図3 WSTS
c = Chart("2027年の半導体市場は約1.4倍。伸びの6割強がメモリ", "世界の半導体市場（億ドル）",
          "WSTS 2026年秋季予測（2026年12月1日）。2026年と2027年は予測", h=760)
data = [("2025年", 2300, 2995, 2661), ("2026年（予測）", 10233, 4645, 3155), ("2027年（予測）", 15348, 6907, 3731)]
y, vmax, WID = 200, 25986, 800
for lab, m, l, o in data:
    c.text((244, y + 45), lab, 28, False, INK, "rm")
    x = 260
    for v, col, fc in [(m, BLUE, "#ffffff"), (l, LIGHTBLUE, INK), (o, GRAY, INK)]:
        w = WID * v / vmax
        c.d.rectangle([x, y, x + w - 3, y + 90], fill=col)
        c.text((x + w / 2, y + 45), f"{v:,}", 24 if w > 88 else 20, True, fc, "mm")
        x += w
    c.text((x + 12, y + 45), f"{m + l + o:,}", 28, True, INK, "lm")
    y += 140
x = 260
for t, col in [("メモリ", BLUE), ("ロジック（計算用など）", LIGHTBLUE), ("そのほか", GRAY)]:
    c.d.rectangle([x, 630, x + 26, 656], fill=col)
    c.text((x + 36, 643), t, 26, False, INK, "lm")
    x += 60 + c.d.textlength(t, font=font(26)) + 30
c.save(p("fig3_semis.png"))

# 図4 DC
c = Chart("2027年に増えるデータセンターの量は、見方が割れている",
          "1年に増えるデータセンターの規模（ギガワット＝使う電力の大きさ）",
          "Data Center Frontier。中国を除く世界。Altimeter の数字は対象の地域がはっきりしない", h=520)
hbars(c, [("2026年（SemiAnalysis）", 25, GRAY, "25"), ("2027年（SemiAnalysis）", 51, BLUE, "51"), ("2027年（Altimeter）", 25, LIGHTBLUE, "25")],
      60, 170, 620, bar_h=64, gap=26, vmax=51, label_w=360)
c.save(p("fig4_dc.png"))

# 図5 タービン
c = Chart("発電用の大型ガスタービンは、注文が3年分を超えてたまっている",
          "GE Vernova、Siemens Energy、三菱重工業の3社の注文残と、世界の1年の生産量（ギガワット）",
          "State of AI Report 2026", h=440)
hbars(c, [("3社の注文残", 220, BLUE, "220"), ("世界で1年につくれる量", 65, GRAY, "60〜70")], 60, 170, 660, bar_h=70, gap=30, vmax=220, label_w=350)
c.save(p("fig5_turbine.png"))

# 図6 電力の不足
c = Chart("米国のデータセンターの電力不足は、2028年に約3倍へ広がる試算",
          "自前の発電などで補っても足りない電力（ギガワット、2026年からの累計）",
          "Morgan Stanley の試算（2026年9月21日）", h=620)
vbars(c, [("2026年", 5, GRAY, "5", False), ("2027年", 12, GRAY, "12", False), ("2028年", 33, BLUE, "33", False)], 250, 500, 300, bar_w=170, gap=130)
c.save(p("fig6_shortfall.png"))
