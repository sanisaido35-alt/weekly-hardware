"""2026-12-22 ニュース号の図表2つ。python charts/make_charts_2026-12-22.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-22")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 米装置3社の中国向けの割合と、12月21日の株価
c = Chart("米装置3社、売上の25〜35%が中国。採決の日に株価3〜4%安",
          "直近の四半期の売上高に占める中国の割合（%）と、2026年12月21日の終値の前日比",
          "FinancialMarkets、Investing.com（2026年12月21日）", h=640)
hbars(c, [("Lam Research", 35, BLUE, "35%　株価 −3.1%"),
          ("KLA", 34.5, BLUE, "34.5%　株価 −3.8%"),
          ("Applied Materials", 25, BLUE, "約25%　株価 −3.2%")],
      40, 200, 560, bar_h=64, gap=40, vmax=35, label_w=330)
c.text((60, 545), "Lam・KLA は2026年7〜9月期、Applied Materials は8〜10月期。同じ日の Nvidia は +0.2%", 24, False, INK2)
c.save(p("fig1_equipment_china.png"))

# 図2 Samsung・SK hynix の2026年の半導体の設備投資
c = Chart("Samsung・SK hynix の半導体投資、約78兆→120兆ウォン超の計画",
          "半導体の設備投資（兆ウォン）。枠だけの棒は通年の計画、塗った棒は実績",
          "AJP（亜洲経済、2026年12月21日）、Seoul Economic Daily（Samsung の2025年の実績）", h=770)
vbars(c, [("Samsung\n2025年 実績", 47.5, GRAY, "47.5", False),
          ("Samsung\n2026年1〜9月", 52.8, BLUE, "52.8", False),
          ("Samsung\n2026年 計画", 76.8, BLUE, "76.8", True),
          ("SK hynix\n2025年 実績", 30.17, GRAY, "30.2", False),
          ("SK hynix\n2026年1〜9月", 31.22, LIGHTBLUE, "31.2", False),
          ("SK hynix\n2026年 計画", 48, LIGHTBLUE, "40兆台後半", True)],
      70, 570, 330, bar_w=130, gap=52, vmax=76.8)
c.text((60, 670), "Samsung は半導体（DS）部門の数字。SK hynix の計画は「40兆ウォン台後半」で、棒の高さは48兆ウォンの目安", 22, False, INK2)
c.save(p("fig2_korea_capex.png"))
