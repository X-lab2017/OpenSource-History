"""在当前目录运行。只用 Python 标准库。"""
import json,collections,csv,pathlib,re
root=pathlib.Path(__file__).resolve().parent
def rows(f):return list(csv.DictReader((root/f).open(encoding='utf8')))
e=rows("episodes.csv"); assert len(e)==260
for yr in range(2022,2028):
 a=[x for x in e if x['date'].startswith(str(yr))]
 print(yr,len(a),sum(int(x['hits'])>0 for x in a),sum(int(x['hits']) for x in a),sum("开源" in x['title'] for x in a))
t={"items":json.loads((root/"chronology.json").read_text()),"disciplines":sorted({f for x in json.loads((root/"chronology.json").read_text()) for f in x["fields"]})}
a=t['items'];c=collections.Counter();du=collections.Counter()
for x in a:
 for f in x['fields']:c[f]+=1;du[f]+=len(x['fields'])>1
print('多学科记录',sum(len(x['fields'])>1 for x in a),sum(c.values()),[(f,c[f],du[f]) for f in t['disciplines']])
for group in [range(1,5),range(5,7),range(7,9)]:
 b=[x for x in a if x['era'] in group];print(group,len(b),sum('研究' in x['line'] for x in b),sum(len(x['fields'])>1 for x in b))
k=rows('koha.csv')
for z in [k[:4],k[4:8],k[:8],k]:
 print(z[0]['release'],len(z),[sum(int(x[k] or 0) for x in z) for k in ['testing_only','union','again','patch_next']])
q=rows('dialogues.csv');assert len(q)==36 and len(set(x['episode'] for x in q))==24
from itertools import combinations
pairs=collections.Counter(tuple(sorted(pair)) for item in a for pair in combinations(item['fields'],2))
print(pairs.most_common(6))
print(sum(int(x['hits']) for x in e if '开源' in x['title']))
assert len(rows('literature.csv'))==161
