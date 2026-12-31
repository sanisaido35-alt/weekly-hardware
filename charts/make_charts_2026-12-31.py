"""2026-12-31 ニュース号の図表3つ。python charts/make_charts_2026-12-31.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-31")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 注文と ASML の1年分の売上
c = Chart("SK hynix の注文は、ASML の1年分の売上の5〜6割",
          "SK hynix が2026年に決めた約2年分の購入額と、ASML が2025年に全世界で売った額（ユーロ）",
          "SK hynix の発表（e-focus）、ASML の2025年の年次報告書（e-focus）", h=640)
y = 160
for name, rows in [("EUV（最も細かい層に使う）", [("SK hynix の注文（3月）", 69.1, BLUE, "69.1億"), ("ASML の2025年の売上", 116.0, GRAY, "116.0億")]),
                   ("DUV（残りの多くの層に使う）", [("SK hynix の注文（12月）", 65.3, BLUE, "65.3億"), ("ASML の2025年の売上", 120.5, GRAY, "120.5億")])]:
    c.text((60, y), name, 28, True)
    hbars(c, rows, 60, y + 46, 660, bar_h=52, gap=14, vmax=120.5, label_w=360)
    y += 210
c.save(p("fig1_orders.png"))

# 図2 お金と半導体の流れ
c = Chart("供給側の Broadcom が、買い手の Oracle に代金を貸す（報道）",
          "The Information が報じた流れ。両社の書類は、融資の相手や半導体の名前を挙げていない",
          "The Next Web、Stock Analysis（The Information の報道と両社の書類）", h=560)
def box(x, w, name, role, col):
    c.d.rounded_rectangle([x, 220, x + w, 400], radius=8, fill=col)
    c.text((x + w / 2, 285), name, 36, True, "#ffffff", "mm")
    c.text((x + w / 2, 342), role, 24, False, "#ffffff", "mm")
def arrow(x1, x2, y, s, col):
    d = 1 if x2 > x1 else -1
    c.d.line([x1, y, x2 - d * 14, y], fill=col, width=6)
    c.d.polygon([(x2, y), (x2 - d * 22, y - 13), (x2 - d * 22, y + 13)], fill=col)
    for i, t in enumerate(s.split("\n")):
        c.text(((x1 + x2) / 2, y - 16 - (len(s.split("\n")) - 1 - i) * 30), t, 24, True, INK, "md")
box(60, 260, "Broadcom", "半導体を供給", BLUE)
box(550, 220, "Oracle", "半導体の買い手", ORANGE)
box(1000, 220, "OpenAI", "半導体を使う", "#52514e")
arrow(332, 538, 262, "最大157億ドル\nを貸す", BLUE)
arrow(332, 538, 322, "半導体", BLUE)
arrow(538, 332, 382, "代金・返済", ORANGE)
arrow(782, 988, 282, "貸し出す\n（可能性）", ORANGE)
arrow(988, 782, 362, "使用料（想定）", "#52514e")
c.text((60, 440), "書類で確認できるのは、融資の契約と条件（年5.5%、5年で返済、機器が担保）まで。", 26, False, INK2)
c.save(p("fig2_flow.png"))

# 図3 Oracle
c = Chart("Oracle の足りないお金は、1年で約2.9倍の298億ドルに",
          "6〜11月の半年間。足りないお金＝設備投資−本業で得たお金（営業キャッシュフロー）",
          "Oracle の四半期報告書（2026年11月30日まで）", h=640)
y = 160
for name, rows in [("2025年6〜11月", [("本業で得たお金", 102, BLUE, "102億ドル"), ("設備投資", 205, ORANGE, "205億ドル")]),
                   ("2026年6〜11月", [("本業で得たお金", 295, BLUE, "295億ドル"), ("設備投資", 593, ORANGE, "593億ドル")])]:
    c.text((60, y), name, 28, True)
    hbars(c, rows, 60, y + 46, 700, bar_h=52, gap=14, vmax=593, label_w=260)
    y += 210
c.save(p("fig3_oracle.png"))
