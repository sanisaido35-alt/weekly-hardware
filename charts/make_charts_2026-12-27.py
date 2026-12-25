"""2026-12-27 分析号の図表6つ。python charts/make_charts_2026-12-27.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *
from datetime import date

OUT = os.path.join(os.path.dirname(__file__), "2026-12-27")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 日程
c = Chart("対象の一覧は4月1日、日本への判断は5月31日まで",
          "2027年1月1日に成立したとして数えた日程（筆者の計算）",
          "S.6088 の本文", h=600)
d0, d1 = date(2027, 1, 1), date(2027, 9, 10)
X0, X1, Y = 110, 1190, 320
px = lambda d: X0 + (X1 - X0) * (d - d0).days / (d1 - d0).days
c.d.line([X0, Y, X1, Y], fill=BASE, width=6)
c.d.line([X0, Y, px(date(2027, 5, 31)), Y], fill=BLUE, width=14)
c.d.line([px(date(2027, 5, 31)), Y, px(date(2027, 8, 29)), Y], fill=LIGHTBLUE, width=14)
for d, day, lines in [(d0, "1月1日", ["成立（仮定）"]),
                      (date(2027, 4, 1), "4月1日", ["装置と工場の一覧", "（90日以内）"]),
                      (date(2027, 5, 31), "5月31日", ["日本への判断", "（150日以内）"]),
                      (date(2027, 8, 29), "8月29日", ["延長した場合の期限", "（最長240日）"])]:
    x = px(d); a = "la" if d == d0 else "ma"; xx = x - 40 if d == d0 else x
    c.d.ellipse([x - 15, Y - 15, x + 15, Y + 15], fill=BLUE, outline=SURF, width=3)
    c.text((xx, Y - 70), day, 32, True, INK, a)
    for i, l in enumerate(lines): c.text((xx, Y + 40 + i * 32), l, 24, False, INK2, a)
c.text((60, 480), "成立が早まれば、ほかの期限もその日数だけ早まる", 22, False, INK2)
c.save(p("fig1_schedule.png"))

# 図2 東京エレクトロンの中国向け
v = [94.0, 168.6, 102.7, 131.2, 153.9, 182.9, 217.2, 259.1, 277.0, 233.9, 279.4, 224.6, 212.1, 254.1, 175.5, 190.7, 222.9, 339.9]
share = {1: "24.5%", 2: "22.4%", 8: "49.9%", 15: "26.8%", 17: "36.4%"}
c = Chart("規制の四半期に39%減り、その後は規制前の約1.6倍に",
          "東京エレクトロンの中国向け売上（四半期、億円）。数字入りの棒は、上段が売上に占める割合",
          "東京エレクトロンの決算説明資料（2023年3月期は半導体製造装置部門、以降は全社）", h=760)
base, PH, x, bw, gap = 590, 330, 80, 46, 17
c.d.line([60, base, 1220, base], fill=BASE, width=2)
for i, s in enumerate(v):
    H = PH * s / 339.9; col = BLUE if i in share else GRAY
    c.d.rounded_rectangle([x, base - H, x + bw, base], radius=4, fill=col)
    if i in share:
        c.text((x + bw / 2, base - H - 8), f"{s*10:,.0f}", 22, True, INK, "md")
        c.text((x + bw / 2, base - H - 36), share[i], 22, True, BLUE, "md")
    if i % 4 == 0: c.text((x, base + 12), f"{2022 + i // 4}年", 24, True, INK2, "la"); c.text((x, base + 42), "4〜6月", 20, False, INK2, "la")
    if i in (2, 5):
        c.d.line([x + bw / 2, 210 if i == 2 else 280, x + bw / 2, base - H - (72 if i == 2 else 8)], fill=ORANGE, width=3)
        c.text((x - 40 if i == 2 else x - 60, 172 if i == 2 else 242), "米国の規制（2022年10月）" if i == 2 else "日本の規制（2023年7月）", 22, True, ORANGE, "la")
    x += bw + gap
c.save(p("fig2_tel_china.png"))

# 図3 AMAT
c = Chart("最大25億ドル減るはずの中国向けは、横ばいのあと4割増えた",
          "Applied Materials の中国向け売上（億ドル、10月末までの年度）",
          "Applied Materials の年次報告書（2022〜2026年度）", h=750)
vbars(c, [("2022年度", 72.5, GRAY, "72.5", False),
          ("2023年度\n会社の見積もり", 47.5, ORANGE, "47.5まで減少も", True),
          ("2023年度\n実績", 72.5, BLUE, "72.5", False),
          ("2024年度", 101.2, BLUE, "101.2", False),
          ("2025年度", 85.3, BLUE, "85.3", False),
          ("2026年度", 93.3, BLUE, "93.3", False)],
      110, 560, 340, bar_w=120, gap=68, vmax=101.2)
c.text((60, 660), "見積もりは、2022年度の実績から会社の示した最大の減少額（25億ドル）を引いた額", 22, False, INK2)
c.save(p("fig3_amat.png"))

# 図4 衛星
c = Chart("規制の強化をはさんで、米国の割合は73%から25%に",
          "商用衛星の世界市場に占める米国の割合（%）。規制の強化は1999年",
          "CSET（ジョージタウン大学）", h=640)
vbars(c, [("1995年", 73, GRAY, "73%", False), ("2005年", 25, BLUE, "25%", False), ("2018年", 44, GRAY, "44%", False)],
      240, 510, 310, bar_w=180, gap=130, vmax=73)
c.save(p("fig4_satellite.png"))

# 図5 比率
c = Chart("米国の規制を受ける2社も、売上の27〜32%は中国向け",
          "直近1年の売上に占める中国向けの割合（%）",
          "各社の決算資料をもとに筆者が計算", h=640)
hbars(c, [("東京エレクトロン", 31.7, BLUE, "約32%"),
          ("Lam Research", 32.46, GRAY, "約32%"),
          ("Applied Materials", 27, GRAY, "27%")],
      40, 180, 640, bar_h=64, gap=40, vmax=32.46, label_w=330)
c.text((60, 550), "東京エレクトロンと Lam は2025年10月〜2026年9月、Applied は2026年10月までの1年", 22, False, INK2)
c.save(p("fig5_share.png"))

# 図6 試算
c = Chart("今の米国並みの規制なら約12%減、厳しければ20〜25%減",
          "東京エレクトロンの2027年3月期の会社予想を基準にした営業利益（億円）",
          "東京エレクトロンの決算短信、Bloomberg Intelligence（BI）をもとに筆者が試算", h=640)
hbars(c, [("会社予想", 11690, GRAY, "11,690"),
          ("中国向けが27%に下がる", 10230, BLUE, "約10,200（−12%）"),
          ("20%減（BI の試算の下限）", 9352, ORANGE, "約9,400"),
          ("25%減（BI の試算の上限）", 8768, ORANGE, "約8,800")],
      40, 180, 480, bar_h=56, gap=30, vmax=11690, label_w=440)
c.text((60, 550), "青は筆者の試算（中国向け33%→27%、ほかの売上と経費は不変と仮定）。橙は BI の減少率を会社予想に当てはめた額", 22, False, INK2)
c.save(p("fig6_scenario.png"))
