"""python replication.py /path/to/cache (files 18.md … 26.md, or a fresh directory)."""
import sys,csv
from pathlib import Path
from collections import Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'practice'))
from koha import files,read
data=[read(y,Path(sys.argv[1]))[:2] for y in files]
rows=[];repeats=[]
for mode in ('all','multiword'):
 def keep(xs):return {x for x in xs if mode=='all' or ' ' in x}
 seq=[(keep(p),keep(t)) for p,t in data]
 cohort=set()
 for i,(p,t) in enumerate(seq):
  cohort |= p|t
  if i==8:break
  q,u=seq[i+1];n=q|u
  for role,group in [('test',t-p),('patch',p-t),('both',p&t)]:
   rows.append([mode,2018+i,role,len(group),len(group&n),len(group&(u-q)),len(group&(q-u)),len(group&q&u),len(group-n)])
 for role in ['test','patch','both']:
  s=[r for r in rows if r[0]==mode and r[2]==role]
  v=[sum(z) for z in zip(*(r[3:] for r in s))]
  print(mode,role,v,round(100*v[1]/v[0],1))
 for threshold in [1,2,3,5,9]:
  c=Counter(x for p,t in seq for x in p|t)
  a=set().union(*(p for p,t in seq))
  repeats.append([mode,threshold,sum(v>=threshold for v in c.values()),sum(v>=threshold and x not in a for x,v in c.items())])
  print(mode,threshold,sum(v>=threshold for v in c.values()),sum(v>=threshold and x not in a for x,v in c.items()))
 assert all(r[4]==sum(r[5:8]) and r[3]==r[4]+r[8] for r in rows)
with open(here/'koha-transitions.csv','w') as f:
 w=csv.writer(f);w.writerow(['filter','year','role','n','seen_next','test_only_next','patch_only_next','both_next','not_seen_next']);w.writerows(rows)
with open(here/'koha-history.csv','w') as f:
 w=csv.writer(f);w.writerow(['history','role','n','seen_next'])
 result=Counter()
 for i in range(1,8):
  past=set().union(*(p|t for p,t in data[:i]));p,t=data[i];q,u=data[i+1]
  for role,g in [('test',t-p),('patch',p-t),('both',p&t)]:
   for k,s in [('observed',g&past),('not_observed',g-past)]:
    result[k,role,0]+=len(s);result[k,role,1]+=len(s&(q|u))
 for k in ['observed','not_observed']:
  for role in ['test','patch','both']:
   a,b=result[k,role,0],result[k,role,1];print(k,role,a,b,round(100*b/a,1));w.writerow([k,role,a,b])
with open(here/'koha-repeat.csv','w') as f:
 w=csv.writer(f);w.writerow(['filter','min_versions','signatures','test_alone']);w.writerows(repeats)
