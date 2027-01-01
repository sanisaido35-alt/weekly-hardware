"""原稿の一文ずつを機械で見る（STYLE.md の C-9、C-10）。python tools/check_sentences.py 原稿.md
出た文は「候補」。人か AI が読んで、直すか残すかを決める。"""
import re,sys
sys.stdout.reconfigure(encoding='utf-8')
L=open(sys.argv[1],encoding='utf-8').read().split('\n');n=0
SAY=r'(?:見込んで|予測して|みて|述べ|説明して|報じ|発表し|指摘し|試算し|しています|としてい|伝え)'
for no,l in enumerate(L,1):
    if not l.strip() or re.match(r'(参考：|\[|!\[|#|>|<!--|---|\*\*)',l): continue
    t=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',l).replace('**','');t=re.sub(r'^- ','',t)
    for s in re.findall(r'[^。]+。?',t):
        b=re.sub(r'（[^）]*）','',s).rstrip('。');w=[]
        m=re.search(r'と、([^、。]{2,30}?)(?:は|が)([^。]*)$',b)
        if m and re.search(SAY,m[2]) and len(b[:m.start()])>12: w.append(f'誰の話か（{m[1]}）が文の後ろにある')
        if len(b)>60: w.append(f'長い（{len(b)}字）')
        if b.count('、')>=4: w.append(f'読点が{b.count("、")}個')
        if len(re.findall(r'(?<![にでとへから])は(?=[、一-龥ァ-ヶA-Za-z0-9])',b))>=3: w.append('「は」が3つ以上')
        if re.search(r'それでも[^。]*ため(?:です|だ)。?$',b): w.append('「それでも」と「ため」がねじれている')
        if re.search(r'(理由|課題|原因|目的|狙い)は[^。]*(ます|ました)。?$',b): w.append('主語が「〜は」なのに「〜ことです」で受けていない')
        g=re.findall(r'[一-龥ァ-ヶーA-Za-z0-9ろつ]{1,8}[^すいただるんせ]?が、',b)
        g=[x for x in g if not re.search(r'(です|ます|ません|した|ない|だ|る|い)が、$',x)]
        if g: w.append('主語の「が」の後の読点：'+'・'.join(g))
        if re.match(r'(理由|原因|課題|背景)(の1つ)?は、',b): w.append('何の理由・課題かが文にない')
        q0=re.findall(r'引いて|引きま|が引く|支えて|目が向|手もある|手があ|が解け',b)
        if q0: w.append('曖昧な言葉：'+'・'.join(q0))
        q=re.findall(r'「([^」]{1,12})」',s)
        if q: w.append('かぎ括弧：'+'・'.join(q))
        if w: n+=1;print(f'{no}行 [{" / ".join(w)}]\n   {s}')
print(f'候補 {n} 件')
