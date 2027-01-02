"""Match both halves of every new spread to the historical record."""
import csv,json,re
from pathlib import Path
topics=list(csv.reader(open('../topics.csv')))[1:]
T,F,L,C=json.load(open('build/text.json'))
facts=list(csv.DictReader(open('../proof/facts.csv')))
lens=Path('lens.txt').read_text().splitlines()
links,pics,ss,r=json.load(open('build/metrics.json'))
byid={};bydir={};byref={}
for n in range(392,400):
 for x,y,k,d,v in T[str(n)]:
  if x<50 and v.isdigit()and len(v)==3 and y<750:
   byid[v]=sorted(int(t)for u,z,k1,d1,t in T[str(n)]if abs(z-y)<.2 and u in (284,322))
for m in [24,46,76,106,144,182,228,274]:
 for n in [m+2,m+3]:
  for x,y,k,d,v in T[str(n)]:
   if x<65 and v.isdigit()and len(v)==3 and y<750:
    bydir[v]=[int(t)for u,z,k1,d1,t in T[str(n)]if u>470 and abs(z-y)<6 and t.isdigit()]
for m in range(326,372):
 for x,y,k,d,v in T[str(m)]:
  if x<41 and y>95 and re.match(r'^\d{3}[　 ]',v):byref[v[:3]]=m
assert len(byid)==len(bydir)==len(byref)==len(topics)==len(lens)==len(facts)==120
assert set(v[-1]for v in L if type(v[-1])==str)<=set(v[-1]for v in links)
w=csv.writer(open('guide.csv','w'),lineterminator='\n')
w.writerow(['词号','主题','左页','右页','跨页版屏号','史料页','左页图版与参数','右页图题','核查事项','依据'])
for (i,word,title,n,ref),spec,rec in zip(topics,lens,facts):
 n=int(n);ref=int(ref)
 assert byid[i]==[n,ref] and bydir[i]==[n] and byref[i]==ref and rec['词号']==i
 title=next(v for x,y,k,d,v in T[str(n+1)] if 50<y<78)
 w.writerow([i,word,n,n+1,n//2+1,ref,spec,title,rec['核对事项'],rec['依据']])
print('120 matches in contents, index, notes and fact register. All existing source URLs retained.')
