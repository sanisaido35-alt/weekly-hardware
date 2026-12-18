"""2026-11-26 分析号（Intel 受託製造）の図表8つ。python charts/make_charts_2026-11-26.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-11-26")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 部門売上の内訳（ドーナツ）
c = Chart("Intel Foundry の売上67億ドルの内訳", "2026年7〜9月期。社内向けは Intel 自身の製品をつくる分", "Intel 決算説明会（2026年10月）")
donut(c, [(4.11, BLUE), (62.89, GRAY)], 400, 400, 230, 95)
c.text((400, 385), "67億ドル", 40, True, INK, "mm")
c.text((400, 430), "部門の売上", 24, False, INK2, "mm")
c.text((720, 300), "社外の顧客", 30, True, BLUE)
c.text((720, 340), "4億1,100万ドル　6.1%", 34, True, INK)
c.text((720, 460), "社内向け（Intel 自身の製品）", 30, True, INK2)
c.text((720, 500), "約62億9,000万ドル　93.9%", 34, True, INK)
c.save(p("fig1_foundry_mix.png"))

# 図2 TSMC との規模の差（2つの棒グラフを上下に）
c = Chart("TSMC との規模の差", "上：2026年7〜9月期の売上　下：2026年の設備投資計画（億ドル）", "TSMC・Intel 決算資料、報道（Intel の2026年設備投資は報道ベース）", h=760)
c.text((60, 160), "売上（7〜9月期）", 28, True, INK)
hbars(c, [("TSMC", 467.2, GRAY, "467.2億ドル"), ("Intel の社外売上", 4.11, BLUE, "4.1億ドル（TSMC の約114分の1）")], 60, 210, 700, label_w=280)
c.text((60, 420), "設備投資（2026年計画）", 28, True, INK)
hbars(c, [("TSMC", 620, GRAY, "600〜640億ドル"), ("Intel（会社全体）", 200, BLUE, "約200億ドル")], 60, 470, 700, label_w=280)
c.save(p("fig2_tsmc_gap.png"))

# 図3 Foundry シェア
c = Chart("受託製造の世界シェア（2026年4〜6月期）", "TSMC が7割超。2位以下は1桁", "TrendForce（2026年9月）")
hbars(c, [("TSMC", 72.5, GRAY, "72.5%"), ("Samsung", 5.9, BLUE, "5.9%"), ("SMIC", 5.4, GRAY, "5.4%"), ("その他", 16.2, GRAY, "16.2%")], 60, 180, 720, label_w=240)
c.text((60, 600), "Intel は上位10社に入っていない", 26, False, INK2)
c.save(p("fig3_share.png"))

# 図4 18A の歩留まり（報道ベース）
c = Chart("18A の歩留まりとして報じられた数字", "公式発表はない。すべて報道ベース", "Reuters、台湾メディア（KeyBanc の推定）、2026年11月の報道")
vbars(c, [("2024年末\n（Reuters）", 5, GRAY, "約5%", False), ("2025年\n（報道）", 10, GRAY, "約10%", False),
          ("2026年7月\n（KeyBanc推定）", 85, BLUE, "約85%", False), ("2026年11月\n（CEO発言）", 70, BLUE, "70%", False)],
      140, 560, 380, bar_w=150, gap=110, vmax=100)
y35 = 560 - 380 * 32.5 / 100
for x in range(110, 1100, 24):
    c.d.line([x, y35, x + 12, y35], fill=ORANGE, width=3)
c.text((120, y35 - 50), "Qualcomm が離れた Samsung 4nm", 22, True, ORANGE, "ld")
c.text((120, y35 - 22), "（2022年、報道30〜35%）", 22, True, ORANGE, "ld")
c.save(p("fig4_yield.png"))

# 図5 外部資金と赤字・設備投資
c = Chart("外部から入った資金は、赤字の約1.3年分", "億ドル。外部資金＝米政府89億ドル＋Nvidia 50億ドル", "Intel 年次報告書、報道")
vbars(c, [("外部資金\n（2025年）", 139, BLUE, "139億", False), ("受託製造の赤字\n（2025年）", 103, GRAY, "103億", False),
          ("設備投資\n（2025年）", 177, GRAY, "177億", False)], 200, 580, 400, bar_w=170, gap=150, vmax=180)
c.save(p("fig5_funding.png"))

# 図6 2番手の年表
ev = [("2010年", "Achronix が Intel の22nm で製造する契約", GRAY, ""),
      ("2013年", "Altera が Intel の14nm で製造する契約", GRAY, ""),
      ("2014年", "IBM、15億ドルを払って製造部門を手放す", ORANGE, "工場が退く"),
      ("2015年", "Intel が Altera を買収。A9 は Samsung と TSMC の2社生産", GRAY, ""),
      ("2016年", "A10 は TSMC が1社で受託", BLUE, "顧客が移る"),
      ("2018年", "GlobalFoundries が7nm 中止。Intel が受託事業を閉じる", ORANGE, "工場が退く"),
      ("2022年", "Snapdragon 8+ Gen 1 が Samsung から TSMC へ", BLUE, "顧客が移る"),
      ("2026年", "Intel、18A で初の社外顧客と契約", INK, "")]
c = Chart("2番手が最先端から消えてきた年表", "橙＝工場側が退いた例　青＝顧客が TSMC に移った例", "各社発表、AnandTech、MacRumors、SemiWiki、Bloomberg", h=60 + 120 + len(ev) * 64 + 80)
y = 170
c.d.line([210, y + 20, 210, y + 20 + (len(ev) - 1) * 64], fill=BASE, width=3)
for yr, s, col, tag in ev:
    c.text((180, y + 20), yr, 26, True, INK, "rm")
    c.d.ellipse([200, y + 10, 220, y + 30], fill=col)
    c.text((245, y + 20), s, 26, False, INK, "lm")
    if tag:
        c.text((1220, y + 20), tag, 24, True, col, "rm")
    y += 64
c.save(p("fig6_timeline.png"))

# 図7 Samsung のシェア
c = Chart("Samsung のファウンドリーのシェア", "大口の顧客が TSMC に移る中で、2割弱から1割未満へ", "TrendForce（2019年は見込み）、eeNews Europe")
vbars(c, [("2019年\n10〜12月期", 17.8, GRAY, "17.8%", False), ("2020年\n通年", 17, GRAY, "約17%", False),
          ("2026年\n4〜6月期", 5.9, BLUE, "5.9%", False)], 230, 580, 380, bar_w=170, gap=150, vmax=20)
c.save(p("fig7_samsung_share.png"))

# 図8 赤字の推移と単純計算
c = Chart("Intel Foundry の営業赤字：実績と単純計算", "億ドル。塗りは実績、枠だけは2025年の縮み方（年30億ドル）が続いた場合", "Intel 年次報告書。2026年以降は筆者の単純計算")
vbars(c, [("2024年", 133, BLUE, "133億", False), ("2025年", 103, BLUE, "103億", False), ("2026年", 73, BLUE, "73億", True),
          ("2027年", 43, BLUE, "43億", True), ("2028年", 13, BLUE, "13億", True)], 150, 580, 380, bar_w=130, gap=80, vmax=140)
c.text((1220, 140), "Intel の目標：2027年末に赤字ゼロ", 24, True, ORANGE, "ra")
c.save(p("fig8_loss.png"))
