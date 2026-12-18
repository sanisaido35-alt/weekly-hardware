"""2026-12-03 分析号の図表6つ。python charts/make_charts_2026-12-03.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-03")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 TSMC の米国への投資の約束（累計）
c = Chart("TSMC が米国への投資として約束した額", "累計、億ドル。発表した時点の額", "TSMC・米商務省の発表、ENR、MacRumors")
rows = [("2020年5月", 120, GRAY, "120", False),
        ("2022年12月", 400, GRAY, "400", False),
        ("2024年4月", 650, GRAY, "650", False),
        ("2025年3月", 1650, GRAY, "1,650", False),
        ("2026年7月", 2650, BLUE, "2,650", False)]
vbars(c, rows, 150, 580, 380, bar_w=140, gap=90)
c.save(p("fig1_tsmc_us_pledge.png"))

# 図2 発表時の生産開始予定と今の見込み（ダンベル）
c = Chart("米国の先端工場、生産開始の予定と今の見込み", "○＝発表時の予定　●＝実績・今の見込み（年・半期だけの時期はその中央に置いた）", "各社の発表、CRN Asia、日経アジア（Tom's Hardware 経由）、SamMobile", h=700)
X0, X1, Y0 = 520, 1080, 600
yr0, yr1 = 2024, 2032
xp = lambda y: X0 + (X1 - X0) * (y - yr0) / (yr1 - yr0)
for y in range(yr0, yr1 + 1):
    c.d.line([xp(y), 170, xp(y), Y0 - 20], fill=GRID, width=2)
    c.text((xp(y), Y0), str(y), 22, False, INK2, "ma")
rows = [("TSMC アリゾナ1棟目（2020年発表）", 2024.5, 2024.8, None, "予定の年に量産"),
        ("TSMC アリゾナ2棟目（2022年発表）", 2026.5, 2027.6, None, "約1年遅れ"),
        ("Samsung テイラー（2021年発表）", 2024.75, 2027.5, None, "約2年半〜3年遅れ"),
        ("Intel オハイオ（2022年発表）", 2025.5, 2030.5, 2031.5, "5〜6年遅れ")]
y = 210
for name, plan, now, now2, lab in rows:
    c.text((X0 - 20, y), name, 25, False, INK, "rm")
    end = now2 or now
    c.d.line([xp(plan), y, xp(end), y], fill=BASE, width=6)
    c.d.ellipse([xp(plan) - 13, y - 13, xp(plan) + 13, y + 13], outline=INK2, width=4, fill=SURF)
    if now2:
        c.d.rounded_rectangle([xp(now) - 13, y - 13, xp(now2) + 13, y + 13], radius=13, fill=BLUE)
    else:
        c.d.ellipse([xp(now) - 13, y - 13, xp(now) + 13, y + 13], fill=BLUE)
    c.text((xp(end) + 24, y), lab, 24, True, INK, "lm") if xp(end) < 1200 else c.text((xp(plan) - 24, y - 34), lab, 24, True, INK, "rm")
    y += 95
c.save(p("fig2_plan_vs_now.png"))

# 図3 着工から生産開始までの期間
c = Chart("着工から生産開始までの期間", "TSMC の工場。月数はおおよそ", "TSMC 発表、DIGITIMES、Tom's Hardware", h=620)
hbars(c, [("WaferTech（1996年着工）", 24, GRAY, "約2年（出荷まで）"),
          ("熊本（2022年着工）", 32, GRAY, "約2年8カ月"),
          ("アリゾナ1棟目（2021年着工）", 42, GRAY, "約3年半"),
          ("テキサス（2027年着工の計画）", 48, BLUE, "約4年（計画）")],
      40, 180, 560, bar_h=60, gap=38, label_w=420)
c.save(p("fig3_build_time.png"))

# 図5 顧客が決まった時期と工場のその後
rows = [("WaferTech", "1996年6月（Altera など3社が出資）", "1998年7月に出荷開始", BLUE),
        ("TSMC アリゾナ1棟目", "2022年12月（Apple）", "予定の年に量産", BLUE),
        ("TSMC アリゾナ2棟目", "2022年12月（Apple）", "約1年遅れ", BLUE),
        ("Samsung テイラー", "2025年7月（Tesla）＝予定の後", "約2年半〜3年遅れ", GRAY),
        ("Intel オハイオ", "社外の顧客の名前なし", "5〜6年遅れ", GRAY),
        ("TSMC テキサス（計画）", "まだなし", "2031年の計画", ORANGE)]
c = Chart("顧客が決まった時期と工場のその後", "青＝生産開始の予定より前に顧客の名前あり　灰＝なし　橙＝今回のテキサス", "TSMC、MacRumors、Tom's Hardware、Intel の発表。Samsung は日経アジアの報道", h=190 + 70 + len(rows) * 78 + 80)
y = 180
c.text((90, y), "工場", 24, True, INK2); c.text((440, y), "顧客の名前が出た時期", 24, True, INK2); c.text((930, y), "その後", 24, True, INK2)
y += 50
for name, cust, res, col in rows:
    c.d.line([60, y - 10, 1220, y - 10], fill=GRID, width=2)
    c.d.ellipse([60, y + 18, 80, y + 38], fill=col)
    c.text((90, y + 28), name, 26, True, INK, "lm")
    c.text((440, y + 28), cust, 25, False, INK, "lm")
    c.text((930, y + 28), res, 25, True, INK, "lm")
    y += 78
c.save(p("fig5_customers.png"))

# 図5 Foxconn の約束と見直し後の契約
c = Chart("Foxconn ウィスコンシン、2017年の約束と2021年の契約", "雇用（人）と投資（億ドル）", "CNBC（2021年4月21日）", h=640)
c.text((60, 170), "雇用", 28, True, INK)
hbars(c, [("2017年の約束", 13000, GRAY, "1万3,000人"), ("2021年の契約", 1454, BLUE, "1,454人（約89%減）")],
      40, 210, 600, bar_h=56, gap=24, label_w=300)
c.text((60, 390), "投資", 28, True, INK)
hbars(c, [("2017年の約束", 100, GRAY, "100億ドル"), ("2021年の契約", 6.72, BLUE, "6.72億ドル（約93%減）")],
      40, 430, 600, bar_h=56, gap=24, label_w=300)
c.save(p("fig4_foxconn.png"))

# 図6 TSMC Arizona の利益
c = Chart("TSMC Arizona の利益", None, "TrendForce（2026年8月17日）、Wccftech")
c.text((60, 96), "子会社 TSMC Arizona の利益、億台湾ドル。2025年は量産が丸1年続いた最初の年", 26, False, INK2)
vbars(c, [("2025年\n（通年）", 161.4, GRAY, "161.4", False),
          ("2026年\n1〜6月", 360.66, BLUE, "360.7", False)], 380, 560, 340, bar_w=180, gap=160)
c.save(p("fig6_arizona_profit.png"))
