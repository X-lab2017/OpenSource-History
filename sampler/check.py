"""请在 sampler 内运行。检查目录、图文页序、书签、内外链接和 Koha 四列关系。"""
import csv,re,fitz
from pathlib import Path
from collections import Counter
def norm(x):
    return re.sub(r'\s','',x).replace('↗','')
d=fitz.open('spreads.pdf')
assert len(d)==29 and [v[2] for v in d.get_toc()]==list(range(1,30))
assert d[0].rect.width*2==d[1].rect.width
assert all(p.rect==d[1].rect for p in list(d)[1:])
rows=list(csv.DictReader(Path('../research/review/selection.csv').open()))
assert [v['新题号'] for v in rows]==[f'V{i:03}' for i in range(1,121)]
for v in rows:
    t=norm(d[5+(int(v['篇'])-1)//2].get_text())
    s=norm(v['新题号'][1:]+v['年份']+v['新题']+v['成书面序'].zfill(3))
    assert s in t,s
pairs={18:11,116:16,156:18,204:21,254:24,312:27}
def links(p):
    return [a['page'] for a in p.get_links() if a['kind']==1]
for p in d:
    for l in p.get_links():
        assert (l['kind']==2 and l['uri'].startswith(('https://','http://'))) or (l['kind']==1 and 0<=l['page']<len(d)),l
    assert '�' not in p.get_text()
    p.get_pixmap(matrix=fitz.Matrix(.25,.25))
for base,page in pairs.items():
    assert page-1 in links(d[1])
    assert page-1 in [a for p in list(d)[5:9] for a in links(p)]
    assert page-1 in links(d[-1])
    for j in range(1 if base==116 else 2):
        p=d[page-1+j]
        assert p.get_label()==f'{base+2*j:03}-{base+2*j+1:03}'
        assert links(p).count(28)==2
assert len({l['uri'] for l in d[-1].get_links() if l['kind']==2})==20
with open('koha.csv') as table:
    counts=[tuple(map(int,r)) for r in list(csv.reader(table))[1:]]
assert all(total==test+both+patch for v,total,test,both,patch in counts)
assert counts[1]==(2,210,61,132,17)
print('目录 120 题、六篇 22 面、史料 20 条及全部导航检查通过。')
print('链接数（1 为内部，2 为外部）',Counter(a['kind'] for p in d for a in p.get_links()))
