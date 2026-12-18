"""2026-12-14 ニュース号の図表3つ。python charts/make_charts_2026-12-14.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from chartlib import *

OUT = os.path.join(os.path.dirname(__file__), "2026-12-14")
os.makedirs(OUT, exist_ok=True)
p = lambda n: os.path.join(OUT, n)

# 図1 Broadcom の AI 半導体の売上（四半期）
c = Chart("Broadcom の売上、1年で増えた分の約9割が AI 半導体", "四半期の売上高（億ドル）。青が AI 半導体、灰色がそれ以外。枠線だけの棒は会社の見通し", "Broadcom の決算発表と決算説明会（2025年12月11日、2026年12月9日）", h=780)
rows = [("2025年8〜10月期\n（2025年度4Q）", 180, 65, False), ("2026年8〜10月期\n（2026年度4Q）", 354, 223, False),
        ("2026年11月〜\n2027年1月期（見通し）", 387, 260, True)]
x, yb, ph, bw, gap, vmax = 150, 620, 420, 200, 170, 387
c.d.line([x - 30, yb, x + 3 * (bw + gap) - 100, yb], fill=BASE, width=2)
for label, tot, ai, hatch in rows:
    H, Ha = ph * tot / vmax, ph * ai / vmax
    if hatch:
        c.d.rectangle([x, yb - H, x + bw, yb - Ha - 3], outline=GRAY, width=4, fill=SURF)
        c.d.rectangle([x, yb - Ha, x + bw, yb], outline=BLUE, width=4, fill=SURF)
    else:
        c.d.rectangle([x, yb - H, x + bw, yb - Ha - 3], fill=GRAY)
        c.d.rectangle([x, yb - Ha, x + bw, yb], fill=BLUE)
    c.text((x + bw / 2, yb - H - 12), f"合計 {tot}億", 26, True, INK, "md")
    c.text((x + bw + 12, yb - Ha / 2), f"AI {ai}億", 24, True, BLUE, "lm")
    c.text((x + bw + 12, yb - (H + Ha) / 2), f"他 {tot - ai}億", 24, False, INK2, "lm")
    for i, line in enumerate(label.split("\n")):
        c.text((x + bw / 2, yb + 14 + i * 30), line, 22, False, INK2, "ma")
    x += bw + gap
c.save(p("fig1_broadcom_ai.png"))

# 図2 TSMC の月次売上と、10〜12月期の見通しに届くための12月の額
c = Chart("TSMC の11月の売上は前月比4.3%減、前年比63.5%増", "月次の売上高（億台湾ドル）。12月は、10〜12月期の見通しに届くのに必要な額", "TSMC の月次売上の発表（2026年12月10日）、10月15日の見通し（1ドル＝31.8台湾ドルの前提）から計算", h=760)
x0, yb, ph, vmax = 150, 600, 380, 5869
vbars(c, [("2025年11月", 3436, GRAY, "3,436", False), ("2026年10月", 5869, GRAY, "5,869", False),
          ("2026年11月", 5619, BLUE, "5,619", False), ("2026年12月\n（下限に必要）", 5143, ORANGE, "5,143", True),
          ("2026年12月\n（上限に必要）", 5779, ORANGE, "5,779", True)], x0, yb, ph, bar_w=150, gap=70, vmax=vmax)
yl = yb - ph * 5619 / vmax
for xx in range(x0 + 3 * 220 - 20, x0 + 5 * 220, 24):
    if x0 + 3 * 220 + 20 < xx < x0 + 3 * 220 + 140:
        continue  # 5,143 の数字を避ける
    c.d.line([xx, yl, xx + 12, yl], fill=BLUE, width=3)
c.text((1255, yl + 8), "5,619", 22, True, BLUE, "ra")
c.text((60, 140), "青の点線：12月が11月と同じ5,619億の場合。必要な額の範囲の上のほうに入る", 24, True, BLUE)
c.save(p("fig2_tsmc_monthly.png"))

# 図3 半導体製造装置の地域別の売上（2026年7〜9月期）
c = Chart("半導体製造装置の売上、7〜9月期は前年比45%増の488億ドル", "地域別の売上高（億ドル）と前年同期比。3四半期続けて過去最高", "SEMI（2026年12月4日）、The Star", h=860)
rows = [("中国", 169.5, GRAY, "169.5億（+16%）"), ("台湾", 114.3, GRAY, "114.3億（+39%）"),
        ("韓国", 99.2, BLUE, "99.2億（+96%）"), ("北米", 46.8, BLUE, "46.8億（+122%）"),
        ("その他", 23.2, GRAY, "23.2億（+71%）"), ("日本", 22.2, GRAY, "22.2億（+21%）"),
        ("欧州", 13.2, BLUE, "13.2億（+153%）")]
hbars(c, rows, 60, 160, 560, bar_h=56, gap=28, label_w=200)
c.text((60, 750), "青は前年同期比で2倍前後以上に増えた地域", 24, False, INK2)
c.save(p("fig3_semi_equipment.png"))
