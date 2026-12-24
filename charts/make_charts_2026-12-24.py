"""2026-12-24 ニュース号の図表2つ。python charts/make_charts_2026-12-24.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-24")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 12月22日の株価の変化
c = Chart("半導体株、1日で4.6%安。S&P 500 の10倍超の下げ",
          "2026年12月22日の終値の前日比（%）",
          "NBC News、The Motley Fool（2026年12月22日）", h=620)
hbars(c, [("AMD", 5.8, BLUE, "−5.8%"),
          ("Nvidia", 4.6, BLUE, "−4.6%"),
          ("半導体株の指数（SOX）", 4.6, BLUE, "−4.6%"),
          ("S&P 500", 0.4, GRAY, "−0.4%")],
      40, 190, 600, bar_h=56, gap=30, vmax=5.8, label_w=360)
c.text((60, 540), "前日（21日）に米下院が法案を可決。22日は S&P Global Ratings が Nvidia を格下げ", 22, False, INK2)
c.save(p("fig1_stocks_1222.png"))

# 図2 SpaceX の買い付け見通しと Nvidia の売上見通し
c = Chart("SpaceX の買い付け見通し、Nvidia の売上の約3分の1",
          "2027年の金額（億ドル）。どちらも報道で示された見通しで、実績ではない",
          "New York Times（2026年12月23日）を伝えた Forbes", h=620)
hbars(c, [("Nvidia の2027年の売上見通し", 7000, GRAY, "約7,000億ドル"),
          ("うち SpaceX の買い付け見通し", 2500, BLUE, "約2,500億ドル")],
      40, 220, 520, bar_h=72, gap=50, vmax=7000, label_w=420)
c.text((60, 520), "2,500億ドル ÷ 7,000億ドル ＝ 約36%（約3分の1）。両社がこの額を確かめたとは報じられていない", 22, False, INK2)
c.save(p("fig2_spacex_nvidia.png"))
