"""2026-12-17 分析号の図表6つ。python charts/make_charts_2026-12-17.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-17")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 Broadcom の AI 半導体と Nvidia のデータセンター部門
c = Chart("Broadcom の AI 半導体、Nvidia のデータセンターの約2割に",
          "四半期の売上高（億ドル）。ネットワーク機器を含む。8〜10月ごろの3カ月",
          "Broadcom・Nvidia の決算発表と決算説明会（2025年11〜12月、2026年11〜12月）", h=800)
yb, ph, vmax = 640, 400, 1076
c.d.line([110, yb, 1220, yb], fill=BASE, width=2)
groups = [("2025年8〜10月", 65, 512, "12.7%"), ("2026年8〜10月", 223, 1076, "20.7%")]
x = 170
for label, a, n, ratio in groups:
    for i, (v, col, name) in enumerate([(a, BLUE, "Broadcom\nAI 半導体"), (n, GRAY, "Nvidia\nデータセンター")]):
        bx = x + i * 170
        H = ph * v / vmax
        c.d.rounded_rectangle([bx, yb - H, bx + 140, yb], radius=4, fill=col)
        c.text((bx + 70, yb - H - 12), f"{v:,}億", 28, True, INK, "md")
        for j, line in enumerate(name.split("\n")):
            c.text((bx + 70, yb + 14 + j * 28), line, 21, False, INK2, "ma")
    c.text((x + 155, yb + 80), label, 26, True, INK, "ma")
    c.text((x - 10, 160), f"Nvidia 比 {ratio}", 30, True, BLUE, "la")
    x += 560
c.save(p("fig1_avgo_vs_nvda.png"))

# 図2 Broadcom の AI 半導体の内訳
c = Chart("Broadcom の AI 半導体の4分の3は、顧客と作る専用チップ",
          "2026年8〜10月期の AI 半導体の売上高223億ドルの内訳（億ドル、概算）",
          "Broadcom の決算説明会（2026年12月9日）。専用チップは「約75%」から計算", h=720)
donut(c, [(167, BLUE), (56, GRAY)], 400, 390, 220, ring=95)
c.text((400, 370), "223億", 44, True, INK, "mm")
c.text((400, 420), "ドル", 26, False, INK2, "mm")
c.d.rectangle([720, 250, 752, 282], fill=BLUE)
c.text((770, 266), "専用チップ（XPU）", 30, True, INK, "lm")
c.text((770, 312), "約167億ドル（約75%）", 28, False, INK, "lm")
c.text((770, 352), "前年同期比 +270%", 26, False, INK2, "lm")
c.d.rectangle([720, 440, 752, 472], fill=GRAY)
c.text((770, 456), "AI 向けのネットワーク", 30, True, INK, "lm")
c.text((770, 502), "約56億ドル（約25%）", 28, False, INK, "lm")
c.save(p("fig2_avgo_ai_mix.png"))

# 図3 年表
c = Chart("専用チップと汎用チップの振り子（年表）", "汎用＝GPU・CPU など誰でも買える半導体。専用＝特定の処理や顧客のために作る ASIC",
          "牧本次生氏の論文、IEEE Spectrum、Google、Network World、TechCrunch、Tom's Hardware、Broadcom ほか", h=1060)
ev = [("1987", "牧本次生氏（日立製作所）が、汎用と専用が約10年で入れ替わる波に気づく", INK),
      ("2013", "ビットコインの採掘で初の専用チップ（Avalon）。GPU は採掘からほぼ姿を消す", BLUE),
      ("2015", "Google が AI の推論用の専用チップ TPU をデータセンターで使い始める", BLUE),
      ("2016", "Intel が AI 半導体の Nervana を4億800万ドルで買収", INK),
      ("2018", "イーサリアム向けの専用機 E3。GPU との差は小さく、GPU 採掘は2022年まで続く", ORANGE),
      ("2020", "Intel が Nervana の学習用チップの開発を止め、Habana（約20億ドルで買収）に切り替え", INK2),
      ("2024", "英 Graphcore を SoftBank が買収。報道で約6億ドル。2020年の評価額は約28億ドル", INK2),
      ("2025", "Nvidia が推論チップの Groq と技術のライセンス契約（報道で200億ドル）", ORANGE),
      ("2026", "Broadcom の専用チップの売上が前年同期比270%増。量産の顧客は3社", BLUE)]
y = 170
c.d.line([190, y, 190, y + 88 * (len(ev) - 1)], fill=BASE, width=4)
for yr, s, col in ev:
    c.d.ellipse([180, y - 10, 200, y + 10], fill=col)
    c.text((150, y), yr, 28, True, INK, "rm")
    c.text((225, y), s, 25, False, INK, "lm")
    y += 88
c.text((225, y - 20), "青：専用が広がった　橙：汎用の GPU が踏みとどまった　灰：外に売る専用のつまずき　黒：その他", 21, False, INK2, "lm")
c.save(p("fig3_timeline.png"))

# 図4 ビットコイン・イーサリアム・今の AI
c = Chart("専用チップが GPU を追い出したのは、差が桁違いのときだった",
          "専用チップが GPU の何倍か。物差しは事例ごとに違う（右の注記）",
          "Bitcoin Magazine（60GH/s と HD 5970 約0.8GH/s から計算）、BitMEX、SemiAnalysis（条件で変わる）", h=820)
hbars(c, [("ビットコイン\n（2013年）", 75, BLUE, "約75倍（処理速度）"),
          ("イーサリアム\n（2018年）", 1.4, ORANGE, "約1.4倍（電力あたりの性能）"),
          ("今の AI\n（TPU v7 対 B200）", 1.5, ORANGE, "約1.1〜1.5倍（1ドルあたりの処理量）")],
      60, 180, 560, bar_h=80, gap=80, vmax=75, label_w=300)
c.text((360, 280), "→ GPU は採掘からほぼ姿を消した", 24, True, BLUE)
c.text((360, 440), "→ GPU での採掘は2022年まで続いた", 24, True, ORANGE)
c.text((360, 600), "→ ？（条件によっては GPU が上回る）", 24, True, ORANGE)
c.text((60, 680), "ビットコインの計算は一つの決まった手順だけ。イーサリアムはメモリを多く使う手順で、専用チップに不利だった", 22, False, INK2)
c.save(p("fig4_btc_eth.png"))

# 図5 AI サーバーに占める専用チップの割合
c = Chart("AI サーバーの台数に占める専用チップ、2027年も3割前後（試算）",
          "台数の割合。2027年は TrendForce の伸び率（全体・GPU とも約30%）からの筆者の試算（枠線）",
          "TrendForce（2026年1月20日、12月4日）。参考値は専用チップ+70〜85%（筆者の仮定）、それ以外+30%", h=800)
yb, ph = 620, 420
rows = [("2026年\n（TrendForce）", 27.8, False), ("2027年\n（試算）", 29.0, True)]
x = 120
c.d.line([100, yb, 1180, yb], fill=BASE, width=2)
for label, asic, hatch in rows:
    Ha = ph * asic / 100
    if hatch:
        c.d.rectangle([x, yb - ph, x + 220, yb - Ha - 3], outline=GRAY, width=4, fill=SURF)
        c.d.rectangle([x, yb - Ha, x + 220, yb], outline=BLUE, width=4, fill=SURF)
        c.text((x + 240, yb - Ha / 2 - 18), "専用チップ 3割前後", 26, True, BLUE, "lm")
        c.text((x + 240, yb - Ha / 2 + 20), "（参考：チップの数の伸びで33〜35%）", 20, False, BLUE, "lm")
        c.text((x + 240, yb - (ph + Ha) / 2), "GPU ほか 7割前後", 26, False, INK2, "lm")
    else:
        c.d.rectangle([x, yb - ph, x + 220, yb - Ha - 3], fill=GRAY)
        c.d.rectangle([x, yb - Ha, x + 220, yb], fill=BLUE)
        c.text((x + 240, yb - Ha / 2), "専用チップ 27.8%", 26, True, BLUE, "lm")
        c.text((x + 240, yb - (ph + Ha) / 2), "GPU 69.7%・その他 2.5%", 26, False, INK2, "lm")
    for i, line in enumerate(label.split("\n")):
        c.text((x + 110, yb + 14 + i * 30), line, 24, False, INK2, "ma")
    x += 560
c.save(p("fig5_asic_share.png"))

# 図6 供給側が抱える顧客のリスク
c = Chart("Broadcom の残価保証は約500億ドル、年間の売上高の3割近く",
          "供給側が顧客の代わりに抱えるリスクの額（億ドル）と、売上に対する大きさ。枠線は見込み",
          "Broadcom の決算説明会（2026年12月9日）、Lucent の年次報告書（2000年9月期。融資の約束67億＋債務保証14億）", h=760)
vbars(c, [("Lucent\n2000年9月末\n（年間売上の24%）", 81, GRAY, "81億", False),
          ("Broadcom\n2026年11月1日", 15, BLUE, "15億", False),
          ("Broadcom\n2027年度末（見込み）\n（2027年度の売上高の約28%、試算）", 500, BLUE, "約500億", True)],
      220, 560, 360, bar_w=200, gap=160, vmax=500)
c.save(p("fig6_rvg.png"))
