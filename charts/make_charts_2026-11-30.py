"""2026-11-30 ニュース号の図表3つ。python charts/make_charts_2026-11-30.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-11-30")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 Nvidia の11日間（年表＋株価）
ev = [("11月12日", "フアン氏が CEO を辞任。クレス CFO が暫定 CEO に", GRAY, ""),
      ("11月17日", "取締役会議長「CEO に戻すつもりはない」", GRAY, ""),
            ("11月23日", "取締役会が全会一致で復帰を決める。株価は31.5%高の165.05ドル", BLUE, "165.05ドル（+31.5%）")]
c = Chart("Nvidia、辞任から復帰までの11日", "株価は11月23日の終値（米ドル）", "Nvidia 発表、CNBC、Motley Fool", h=60 + 120 + len(ev) * 80 + 90)
y = 175
c.d.line([230, y + 20, 230, y + 20 + (len(ev) - 1) * 80], fill=BASE, width=3)
for d, s, col, tag in ev:
    c.text((200, y + 20), d, 26, True, INK, "rm")
    c.d.ellipse([220, y + 10, 240, y + 30], fill=col)
    c.text((265, y + 20), s, 26, False, INK, "lm")
    y += 80
c.save(p("fig1_nvidia_timeline.png"))

# 図2 TSMC テキサス計画の内訳（ドーナツ）
c = Chart("TSMC テキサス計画226億ドルの内訳", "申請書の計画。製造装置の多くは2030年に使う予定", "Tom's Hardware（2026年11月26日）が報じた TSMC の申請書")
donut(c, [(140, BLUE), (86, GRAY)], 400, 400, 230, 95)
c.text((400, 385), "226億ドル", 40, True, INK, "mm")
c.text((400, 430), "計画の総額", 24, False, INK2, "mm")
c.text((720, 300), "製造装置", 30, True, BLUE)
c.text((720, 340), "140億ドル　約62%", 34, True, INK)
c.text((720, 460), "装置以外（差し引き）", 30, True, INK2)
c.text((720, 500), "約86億ドル　約38%", 34, True, INK)
c.text((720, 590), "生産開始は2031年（2nm 以下）", 26, False, INK2)
c.save(p("fig2_tsmc_texas.png"))

# 図3 coprod の試作拠点の計画
c = Chart("coprod が掲げる試作1サイクルの短縮", "ローザンヌに新しくつくる試作拠点の計画（時間）", "SiliconANGLE（2026年11月23日）。数字は会社の計画")
hbars(c, [("拠点ができる前", 336, GRAY, "2週間（336時間）"), ("拠点ができた後", 24, BLUE, "24時間（14分の1）")], 60, 220, 640, bar_h=70, gap=60, label_w=300)
c.save(p("fig3_coprod.png"))
