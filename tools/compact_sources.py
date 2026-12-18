"""出典を短くする（STYLE.md E-3）。本文の「参考：」と末尾の出典一覧のリンク名を、媒体名だけにする。
使い方: python tools/compact_sources.py 記事.md   （上書き）
"""
import re, sys

LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')


def media(text):
    m = re.search(r'（([^（）]+)）$', text)
    if m:
        name = m.group(1)
    elif '：' in text:
        name = text.split('：')[0]
    else:
        name = text.split()[0]
    return name.replace('、', ' ').replace(' 掲載', '').strip()


def compact(links):
    seen, out = {}, []
    for text, url in links:
        n = media(text)
        seen[n] = seen.get(n, 0) + 1
        out.append(f'[{n}{"" if seen[n] == 1 else seen[n]}]({url})')
    return '、'.join(out)


path = sys.argv[1]
lines = open(path, encoding='utf-8').read().split('\n')
out, i = [], 0
while i < len(lines):
    l = lines[i]
    if l.startswith('参考：'):
        out.append('参考：' + compact(LINK.findall(l)))
    elif l.strip() == '**出典**':
        links = []
        i += 1
        while i < len(lines) and (lines[i].startswith('- ') or not lines[i].strip()):
            links += [(t.split('：')[0] if '：' in t else t, u) for t, u in LINK.findall(lines[i])]
            i += 1
        # 媒体名ごとにまとめる
        out.append('**出典**')
        out.append('')
        out.append(compact([(f'（{t}）', u) for t, u in links]))
        continue
    else:
        out.append(l)
    i += 1
open(path, 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n')
print('ok')
