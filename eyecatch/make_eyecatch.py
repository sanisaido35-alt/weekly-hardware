"""週刊ハードウェアの見出し画像を作る。note 推奨サイズ 1280x670。
使い方: python make_eyecatch.py 出力.png "週ラベル" "大きい数字" "数字の説明" ["号の種類"]
"""
import sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1280, 670
F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
out, week, big, caption = sys.argv[1:5]
kind = sys.argv[5] if len(sys.argv) > 5 else "今週のハードウェアニュース"
NAVY, ACC, WHITE, GRAY = (15, 27, 45), (0, 180, 140), (255, 255, 255), (170, 182, 198)
im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 18, H], fill=ACC)
d.text((80, 64), "週刊ハードウェア", font=font("BIZ-UDGothicB.ttc", 40), fill=WHITE)
d.text((80, 122), f"{kind}｜{week}", font=font("BIZ-UDGothicR.ttc", 32), fill=GRAY)
# 大きい数字：幅に収まるまで縮める
size = 190
while True:
    fb = font("BIZ-UDGothicB.ttc", size)
    if d.textlength(big, font=fb) <= W - 160 or size <= 80: break
    size -= 6
d.text((80, 250), big, font=fb, fill=ACC)
fc = font("BIZ-UDGothicB.ttc", 46)
y = 250 + size + 40
for line in caption.split("\n"):
    d.text((80, y), line, font=fc, fill=WHITE); y += 62
im.save(out)
print(out)
