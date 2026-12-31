"""日付つきの2段階の数字を並べる見出し画像（2026-12-31 精製銅の速報）。"""
from PIL import Image, ImageDraw, ImageFont
f=lambda n,s: ImageFont.truetype("C:/Windows/Fonts/"+n,s)
B,R="BIZ-UDGothicB.ttc","BIZ-UDGothicR.ttc"
NAVY,ACC,WHITE,GRAY=(15,27,45),(0,180,140),(255,255,255),(170,182,198)
im=Image.new("RGB",(1280,670),NAVY); d=ImageDraw.Draw(im)
d.rectangle([0,0,18,670],fill=ACC)
d.text((80,64),"週刊ハードウェア",font=f(B,40),fill=WHITE)
d.rounded_rectangle([80,120,330,172],radius=6,fill=(214,48,49)); d.text((205,146),"緊急ニュース",font=f(B,34),fill=WHITE,anchor="mm")
d.text((350,146),"2026年12月31日",font=f(R,32),fill=GRAY,anchor="lm")
for cx,day,pct in((330,"2027年1月1日","15%"),(950,"2028年1月1日","30%")):
    d.text((cx,250),day,font=f(B,56),fill=WHITE,anchor="mm")
    d.text((cx,390),pct,font=f(B,190),fill=ACC,anchor="mm")
d.line([(565,390),(690,390)],fill=WHITE,width=14); d.polygon([(720,390),(675,358),(675,422)],fill=WHITE)
d.text((80,520),"米国が輸入する精製銅にかける関税",font=f(B,46),fill=WHITE)
d.text((80,582),"輸入に頼る割合57%を下げる狙い",font=f(B,46),fill=WHITE)
im.save("eyecatch/2026-12-31-copper.png")
