"""叙事稿的结构和可跳转的资料索引。"""
import csv
from pathlib import Path
from text import *
root=Path(__file__).resolve().parent
def tsv(file):
 with (root/file).open(encoding='utf-8') as f:return list(csv.reader(f,delimiter='\t'))
former={int(e[0]):(e[1],e[3])for e in tsv('../origins/sources.tsv')}
stories=[tsv(f'p{i}.tsv') for i in range(1,9)]
allrows=sum(stories,[])
assert [len(x) for x in stories]==[8,12,12,16,16,20,20,16]
assert [v[0] for v in allrows]==[f'{i:03}'for i in range(1,121)]
assert all(len(t)==11 and t[8].startswith('https://en.wikipedia.org/wiki/') and t[10].startswith("http")for t in allrows)
assert all(int(a[1])<=int(b[1])for a,b in zip(allrows,allrows[1:]))
def ref(k):
 if type(k)==int:return former[k]
 if k[0]=='#':
  it=allrows[int(k[1:])-1];return it[9],it[10]
 return extra[k]
def era(i):
 st=stories[i];return st[0][1]+' — '+st[-1][1]
def mark(i):return '第'+num[i]+'篇'
def topic(n):return allrows[n-1][2]
def storylink(n):return f'e{(n-1)//4*4+1}'
plan=[('cover','封面',1),('intro','写给读者与目录',1),('pro','序章　开源是在哪一天诞生的？',1)]
for i,st in enumerate(stories):
 assert len(heads[i][4])*4==len(st)
 plan.append(('c'+str(i),mark(i)+'　'+names[i],1))
 for j,s in enumerate(heads[i][4]):plan.append((storylink(int(st[4*j][0])),s,2))
 plan.append(('f'+str(i),'史料特写　'+features[i][0],2))
plan+=[('study','从十个学科再读这段历史',1),('end','尾声与阅读说明',1)]
pages={p[0]:i*2 for i,p in enumerate(plan)}
def fol(k):return f'{pages[k]:03}'
assert len(plan)==51
