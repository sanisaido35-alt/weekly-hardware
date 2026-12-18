"""2026-12-07 ニュース号の図表3つ。python charts/make_charts_2026-12-07.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-07")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 Nvidia の2週間（年表）
ev = [("11月19日", "米国の新しい輸出規制が始まる", GRAY),
      ("11月23日", "フアン氏の CEO 復帰を発表", GRAY),
      ("11月下旬", "協力会社にサーバーの出荷停止を伝えたと報道（日経アジア）", GRAY),
      ("12月3日", "フアン氏が上院で証言。半導体を載せた機器の中国への密輸を認める", GRAY),
      ("12月4日", "四半期報告書を期限に出せず。株価は7.81%安", BLUE),
      ("12月9日", "延長後の提出期限", ORANGE)]
c = Chart("Nvidia、輸出規制から報告書の延期まで", "2026年11月19日〜12月9日の出来事", "TechCrunch、日経アジア、TechPowerUp、Fox Business、VLSI Korea", h=60 + 120 + len(ev) * 80 + 90)
y = 175
c.d.line([230, y + 20, 230, y + 20 + (len(ev) - 1) * 80], fill=BASE, width=3)
for d, s, col in ev:
    c.text((200, y + 20), d, 26, True, INK, "rm")
    c.d.ellipse([220, y + 10, 240, y + 30], fill=col)
    c.text((265, y + 20), s, 26, col == BLUE, INK, "lm")
    y += 80
c.save(p("fig1_nvidia_timeline.png"))

# 図2 WSTS の予測（積み上げ棒：メモリとそれ以外）
rows = [("2025年（実績）", 795.6, 230.0, "7,956億ドル", "28.9%", "2,300億ドル"),
        ("2026年（予測）", 1803.2, 1023.3, "1兆8,032億ドル", "56.7%", "1兆233億ドル"),
        ("2027年（予測）", 2598.6, 1534.8, "2兆5,986億ドル", "59.1%", "1兆5,348億ドル")]
c = Chart("世界の半導体市場、2026年は2025年の約2.3倍", "WSTS の2026年秋の予測。青がメモリ、灰色がメモリ以外", "WSTS（2026年12月1日）。割合は WSTS の数字から計算", h=760)
x, y_base, plot_h, bw, gap, vmax = 110, 620, 400, 170, 230, 2598.6
c.d.line([x - 30, y_base, x + 3 * (bw + gap) - 60, y_base], fill=BASE, width=2)
for label, tot, mem, tt, share, mt in rows:
    H, Hm = plot_h * tot / vmax, plot_h * mem / vmax
    c.d.rectangle([x, y_base - H, x + bw, y_base - Hm - 2], fill=GRAY)
    c.d.rectangle([x, y_base - Hm, x + bw, y_base], fill=BLUE)
    c.text((x + bw / 2, y_base - H - 12), tt, 28, True, INK, "md")
    ym = y_base - max(Hm / 2, 34)
    c.text((x + bw + 14, ym - 16), "メモリ " + share, 24, True, BLUE, "lm")
    c.text((x + bw + 14, ym + 16), mt, 24, True, BLUE, "lm")
    c.text((x + bw / 2, y_base + 14), label, 24, False, INK2, "ma")
    x += bw + gap
c.save(p("fig2_wsts.png"))

# 図3 キオクシアの自社株買い
c = Chart("キオクシアの自社株買いの枠は、8カ月分の利益とほぼ同じ", "新しい枠は上限で、実際に買う額は決まっていない", "キオクシアホールディングスの発表（2026年12月4日）、ビジネス+IT、VLSI Korea")
hbars(c, [("2026年8月の自社株買い", 8000, GRAY, "8,000億円"),
          ("新しい枠（上限）", 22000, BLUE, "2兆2,000億円"),
          ("2026年4〜11月の利益", 22149, GRAY, "2兆2,149億円")], 60, 190, 520, bar_h=70, gap=50, label_w=360)
c.text((60, 580), "株数の上限は4億株（自己株式を除く発行済み株式の25.0%）。期間は2026年12月21日〜2027年3月31日", 24, False, INK2)
c.save(p("fig3_kioxia.png"))

# 図4 ハッシュプライスの過去最低と、旧型機の採算ライン
c = Chart("ビットコイン採掘の収益、旧型機の採算ラインを下回る", "ハッシュプライスの主な過去最低（1ペタハッシュ毎秒・1日あたり、米ドル）。12月5日は日中の値", "Luxor の Hashrate Index と Coindoo の試算（2026年12月6日）。採算ラインは電気代1kWh 5セントの場合")
x0, yb, ph, vmax = 130, 590, 360, 37.70
vbars(c, [("2024年8月", 37.70, GRAY, "37.70", False), ("2025年11月", 35.06, GRAY, "35.06", False),
          ("2026年6月6日", 27.74, GRAY, "27.74", False), ("2026年11月29日", 25.93, GRAY, "25.93", False),
          ("2026年12月5日", 18.59, BLUE, "18.59", False)], x0, yb, ph, bar_w=130, gap=80, vmax=vmax)
yl = yb - ph * 35.40 / vmax
for xx in range(x0 - 20, 1160, 24):
    c.d.line([xx, yl, xx + 12, yl], fill=ORANGE, width=3)
c.text((1250, yl + 10), "35.40", 24, True, ORANGE, "ra")
c.text((1250, yl + 40), "S19j Pro が電気代を", 20, False, ORANGE, "ra")
c.text((1250, yl + 64), "まかなえる水準", 20, False, ORANGE, "ra")
c.save(p("fig4_hashprice.png"))
