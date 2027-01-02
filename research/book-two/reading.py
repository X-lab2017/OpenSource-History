"""Produce a browsable Markdown edition from the editorial text files."""
from pathlib import Path
import os,csv
os.chdir(Path(__file__).resolve().parent)
def lines(p): return Path(p).read_text().strip().splitlines()
def groups(p,n):
 data=lines(p);assert len(data)%n==0
 return [[g[0][1:].split('|'),*g[1:]] for g in (data[i:i+n] for i in range(0,len(data),n))]
cs=groups('chapters.txt',16);ps=groups('claims.txt',7)
rs=[l.split('|') for l in lines('relations.txt')]
src=list(csv.DictReader(open('sources.csv')))
doc=['# 开源究竟改变了什么','## 全书思想体系、学科结构与原创命题规划','2027 年 1 月 2 日　第一阶段研究评审稿 · 论证正文','[页级审读](pages.tsv) · [章与命题的对应关系](matrix.csv) · [文献与原件](sources.csv) · [编印说明](README.md)','开放许可改变后来者可以采取的行动。要让这些机会变成社会创新能力，人们还要能独立查错、改变做法，并让其他人接着用。以下命题供检验，教学场景与拟写片段均按设例读。','## 五项判断']
for m in ps:
 doc+=['### '+'　'.join(m[0][:2]),m[1]]
 for l in m[2:6]:
  a,b=l.split('|');doc.append('**'+a+'**　'+b)
 doc+=['> '+m[-1]]
for i,g in enumerate(cs):
 if i in [0,3,7]:doc+=['## '+{0:'第一篇　知识怎样越过原来的边界',3:'第二篇　共同劳动怎样组织起来',7:'第三篇　创新能力怎样积累'}[i]]
 m=g[0];doc+=['### %02d　%s　%s'%(i+1,m[0],m[1]),'主论「'+ps[m[2].index('1')][0][0]+'」　建议篇幅 '+m[3]+' 页',g[1],'#### 思想的来路']
 for l in g[2:6]:
  yr,a,b=l.split('|');doc+=['**'+yr+'　'+a+'**　'+b]
 doc+=[g[6],'#### 四节与图解']
 for l in g[7:11]:
  a,b=l.split('|');doc+=['**'+a+'**　'+b]
 doc+=[g[11],'#### 试读与检验','> '+g[12]]
 for j,s in enumerate(m[2]):
  if s!='0':doc+=['**'+['','主论','支撑','限制'][int(s)]+'　'+ps[j][0][0]+'**　'+rs[i][j]]
 a,b=g[13].split('|');doc+=['**'+a+'**　'+b,g[14],g[15],' · '.join('['+s['id']+' '+s['短题']+']('+s['url']+')' for s in src[i*6:i*6+6])]
Path('reading.md').write_text('\n\n'.join(doc)+'\n')
