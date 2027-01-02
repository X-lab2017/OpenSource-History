import csv,collections
from pathlib import Path
a=list(csv.reader(open('../topics.csv' if Path('../topics.csv').is_file() else '../book/edition/topics.csv')))[1:]
b=Path('artbrief.txt').read_text().splitlines();assert len(a)==len(b)==120
picks=[1,14,21,34,64,66,104,118]
with open('matrix.csv','w')as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('词号 词条 原页 史料页 原标题 图类 设计指令 样书进度'.split())
 for i,((num,word,title,n,ref),l) in enumerate(zip(a,b),1):
  w.writerow([num,word,n,ref,title,l[0],l[2:],'样书第%d页'%(7+picks.index(i)*4) if i in picks else '设计提案'])
print(collections.Counter(l[0] for l in b))
