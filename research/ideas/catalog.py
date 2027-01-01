"""Shared reader and integrity checks. No network or external services."""
from pathlib import Path
import json
import re
from collections import Counter

ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'data.json').read_text(encoding='utf-8'))
timeline=json.loads((ROOT/'../../timeline/timeline.json').read_text(encoding='utf-8'))
E,S,B,Q,H,P=(data[k] for k in ['eras','studies','references','debates','hypotheses','persons'])
T=timeline['items']
index={x['id']:x for g in (T,E,S,B,Q,H,P) for x in g}
assert len(index)==sum(map(len,[T,E,S,B,Q,H,P]))
inverted={x['id']:[] for x in T}
assert [len(x) for x in (E,S,B,Q,H,P,T)]==[8,30,150,12,4,50,180]
assert len(set(x['url'] for x in B))==len(B)
for row in B:
    assert row['url'].startswith('https://')
    for a in row['links']:
        inverted[a['event']].append((row['id'],a['relation']=='同一文献或事件记录'))
for refs in inverted.values():
    assert refs and len(set(refs))==len(refs)
    refs.sort(key=lambda x:(not x[1],x[0]))
links=sum(map(len,inverted.values()))
direct=sum(int(f) for rs in inverted.values() for _,f in rs)
counts=Counter(r['category'] for r in B)
assert [d for s in S for d in s['readings']]==[x['id'] for x in B]
for l in (S,E,Q,H):
    for obj in l:
        for prop in ('events','readings','related'):
            for item in obj.get(prop,[]):assert item in index,item
for obj in P:assert obj['document'] in index and obj['event'] in index
for k in re.findall(r'\b[DT]\d{3}\b',json.dumps(data,ensure_ascii=False)): assert k in index,k

def dest(k):
    pos=int(k[1:])-1
    return {'T':89+pos//12,'P':84+pos//10,'S':14+pos*2,'D':15+2*(pos//5),
            'H':80+pos,'Q':74+pos//2,'E':6+pos}[k[0]]
if __name__=='__main__':
    print('Timeline:',len(T),'Documents:',dict(counts),'Links:',links,'Direct:',direct)
