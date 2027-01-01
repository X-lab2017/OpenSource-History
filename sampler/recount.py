"""复核九个固定版本。缓存可只含 18.md 到 26.md，文件标识由原脚本验证。"""
import sys,csv
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path('../research/practice').resolve()))
from koha import files,read
series=[read(year,Path(sys.argv[1]))[:2] for year in files]
counts=Counter(x for p,t in series for x in p|t)
patch=set().union(*(p for p,t in series))
test=set().union(*(t for p,t in series))
with open('koha.csv','w') as out:
 w=csv.writer(out)
 w.writerow(['min_versions','total','test','both','patch'])
 for v in [1,2,3,5,9]:
  ids={a for a,b in counts.items() if b>=v}
  w.writerow([v,len(ids),len(ids-patch),len(ids&test&patch),len(ids-test)])
