"""从正文与图解生成可在仓库中逐页阅读、查证的 Markdown。"""
from build import *
from xml.etree import ElementTree as etree
Path('figures').mkdir(exist_ok=True)
def draw(key):
 h,a,labels=fig(key)
 a=r(0,0,744,h,N)+a
 for x,y,w,v,fs,c in labels:
  a+=f'<text x="{x+w/2:.2f}" y="{y+1.08*fs:.2f}" text-anchor="middle" font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif" font-size="{fs}" font-weight="700" fill="{c}">{esc(v)}</text>'
 val=svg(a,744,h)
 etree.fromstring(val)
 Path('figures/'+key+'.svg').write_text(val+'\n')
def snippets():
 import re
 return [s for s in re.findall(r"box\(56,(?:190|340|710),632,'(.*?)',20,N",read('build.py'))]
md=['# 全球开源科技简史 · 开源是怎样诞生的','[阅读说明](README.md) · [史料与原件](sources.md) · [第一篇八题及全书目录](../research/review/selection.csv)','## 写给读者　一个陌生人，能把程序带走吗？']+snippets()
for k,(lab,yr,title0,src,items) in book.items():
 if k=='A1':md+=['## 跨篇通读　从 UNIX 到开源的诞生']
 if k=='16':md+=['## 第一篇　开源从哪里来','1949—1968　程序共享与开源的前史'];continue
 md+=[f'### {num(k)}　{title0}',f'**{lab}**　{yr}']
 for line0 in items:
  if line0.startswith('%'):
   key,cap=line0[1:].split('|');draw(key)
   md+=[f'![{cap}](figures/{key}.svg)',f'*{cap}*']
  elif line0.startswith('#'):md+=['**'+line0[1:]+'**']
  elif line0.startswith('!'):md+=['> '+line0[1:].replace('<br>','')]
  else:md+=[line0]
 md+=['史料　'+' · '.join(f'[{i:02}]({refs[i][2]})' for i in src)]
md+=['## 半个世纪，十个时刻','| 年份 | 人与机构 | 变化 | 面序 |\n|---|---|---|---|\n'+'\n'.join('| '+' | '.join(x.split('\t'))+' |' for x in read('connections.tsv').splitlines())]
tt,*synth=read('synthesis.txt').splitlines()
md+=['## '+tt]+synth+['## 十个学科读一段历史']
for f,q,t,x,y in fields:
 md+=['### '+f+'　'+q,t+'　（'+num(x)+'、'+num(y)+'）']
Path('chapter.md').write_text('\n\n'.join(md)+'\n')
s=['# 第一篇及跨篇通读 · 史料索引','[回到书稿](chapter.md)　·　[阅读说明](README.md)']
for j,(t,v,u) in refs.items():
 loc='、'.join(num(k) for k,rec in book.items() if j in rec[3])
 s+=[f'**{j:02}　[{t}]({u})**　／　{loc}',v]
Path('sources.md').write_text('\n\n'.join(s)+'\n')
print('Markdown 与 SVG 图解已更新。')
