import re,sys,html,json
lines=open(sys.argv[1],encoding='utf-8').read().split('\n')
title=lines[0].lstrip('# ').strip()
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:f'<a href="{m.group(2)}">{m.group(1)}</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'`([^`]+)`',r'\1',t)
out=[];quote=[];lst=[]
def fl():
    global lst
    if lst: out.append('<ul>'+''.join(f'<li>{"　・" if l else ""}{inline(t)}</li>' for l,t in lst)+'</ul>'); lst=[]
for l in lines[1:]:
    m=re.match(r'^(\s*)- (.*)',l)
    if m: lst.append((len(m.group(1))>=2,m.group(2))); continue
    fl()
    if l.startswith('> '): quote.append(l[2:]); continue
    if not l.strip() or l.startswith('<!--'): continue
    m2=re.match(r'^!\[([^\]]*)\]\(([^)]+)\)',l)
    if m2: out.append(f'<p>【図をここに入れる：{m2.group(2).split("/")[-1]}】</p>'); continue
    if l.startswith('### '): out.append(f'<h3>{inline(l[4:])}</h3>')
    elif l.startswith('## '): out.append(f'<h2>{inline(l[3:])}</h2>')
    elif l.strip()=='---': out.append('<hr>')
    else: out.append(f'<p>{inline(l)}</p>')
fl()
json.dump({'title':title,'quote':quote,'html':''.join(out)},open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False)
