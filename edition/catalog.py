"""Create a chapter-by-chapter index for contributors."""
from pathlib import Path
import csv
data=list(csv.reader(open('topics.csv')))[1:]
names=['开源之前的共享世界','软件开始单独计价','争取软件自由','互联网上的合作者','开源有了名字','从代码到开放协作','谁来维护共同的基础','人工智能时代的开源']
starts=[1,9,21,33,49,65,85,105,121]
def link(n):
 v=(int(n)-1)//10*10+1
 return f'[{n}](pages/{v:03}.tsv)'
rows=['# 全球开源科技简史 · 词条与史料','印刷页码可直接进入对应的十页排版源文件。查找行首的 `# 页码`，如 `# 028`。']
for j,t in enumerate(names):
 rows+=['',f'## 第{"一二三四五六七八"[j]}篇　{t}','','| 编号 | 词条 | 故事 | 正文 | 史料 |','|---|---|---|---:|---:|']
 for k,title,q,page,ref in data[starts[j]-1:starts[j+1]-1]:
  rows.append(f'| {k} | {title} | {q} | {link(page)} | {link(ref)} |')
Path('catalog.md').write_text('\n'.join(rows)+'\n')
