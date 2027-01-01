"""从 timeline.json 生成可检索的离线网页及 Markdown 目录。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D = json.loads((ROOT/'timeline.json').read_text(encoding='utf-8'))
A, E = D['items'], D['eras']
pairs, edges, routes, F = D['studies'], D['links'], D['topics'], D['disciplines']
I = {r['id']: r for r in A}
assert len(I) == len(A)
out = {}
def cid(e):return 'chapters/'+str(e['num']).zfill(2)+'.md'
def go(a,p=''):return '['+a['id']+'　'+str(a['year'])+'　'+a['title']+']('+p+cid(E[a['era']-1])+'#'+a['id'].lower()+')'
def cite(x):return '['+x['label']+']('+x['url']+')' + ('（检索摘录）' if x['access']=='检索摘录' else '')
out={}
for e in E:
 rows=[a for a in A if a['era']==e['num']]
 b=[f"# {e['num']:02}　{e['title']}",f"{e['start']}—{e['end']}　·　[回到总目](../README.md)　·　[史料关系](../relations.md)",'## '+e['question'],e['intro']]
 for pair in pairs:
  if pair['era']==e['num']:
   b+=['### '+pair['title'],pair['note'],'\n'.join('- '+go(I[k],'../') for k in pair['items'])]
 for a in rows:
  b+=['<a id="'+a['id'].lower()+'"></a>',f"## {a['id']}　{a['year']} 年　{a['title']}",f"{a['line']}　/　{a['kind']}　/　{a['place']}　/　阅读版第 {a['page']} 页"+(f"　/　原样目 {a['anchor']:02}" if a['anchor'] else ''),a['account'],'**'+a['question']+'**','学科视角　'+'、'.join(a['fields']),'专题　'+'、'.join(a['topics'])]
  if a['terms']:b+=['英文检索词　'+a['terms']]
  b+=['史料　'+'　·　'.join(cite(s) for s in a['sources'])]
  b+=['[关联文献与对读材料](../../research/ideas/timeline-index.md#'+a['id'].lower()+')']
  ls=[r for r in edges if a['id'] in (r['start'],r['end'])]
  if ls:b+=['\n'.join('- '+r['kind']+'　'+go(I[r['end'] if a['id']==r['start'] else r['start']],'../')+'　'+r['note']+'　'+cite(r['source']) for r in ls)]
 out[cid(e)]='\n\n'.join(b)
out['relations.md']='# 有出处的关系\n\n[返回总目](README.md)\n\n关系从左向右读。关联说明列出实际行为，顺序按后项记录编排。\n\n| 前项 | 关系 | 后项 | 说明 | 出处 |\n|---|---|---|---|---|\n'+'\n'.join('| '+' | '.join([go(I[r['start']]),r['kind'],go(I[r['end']]),r['note'],cite(r['source'])])+' |' for r in edges)
out['topics.md']='# 研究路径\n\n[返回总目](README.md)\n\n跨篇阅读不表示史实因果。每项可跳转到对应记录。\n\n'+'\n\n'.join('## '+t['title']+'\n\n**'+t['question']+'**\n\n'+t['note']+'\n\n'+'\n'.join('- '+go(I[k])for k in t['items'])for t in routes)
out['fields.md']='# 按学科检索\n\n[返回总目](README.md)\n\n视角由编者加注，先列思想和研究，再列实践与制度。同一记录可出现在不同学科中。\n\n'+'\n\n'.join('## '+f+'\n\n'+'\n'.join('- '+go(a)+'　'+a['line'] for a in sorted(A,key=lambda a:a['line']!='思想与研究') if f in a['fields'])for f in F)
out['references.md']='# 引注核对表\n\n[返回总目](README.md)\n\n按引注列出。检索摘录另列于最前，建议正式征引前优先核对。页面记录包括书目记录和公开摘要，并不表示逐页通读。\n\n| 编号 | 标题 | 出处 | 本轮依据 |\n|---|---|---|---|\n'+'\n'.join('| '+a['id']+' | '+a['title']+' | '+cite(s)+' | '+s['access']+' |' for a,s in sorted([(a,s)for a in A for s in a['sources']],key=lambda z:z[1]['access']!='检索摘录'))
out['anchors.md']='# 从上版样目查本版年表\n\n[返回总目](README.md)\n\n按《开源科技百科》体例讨论稿第 6 至 9 页的顺序。每个题目指向一个代表性史料节点，展开关系表可找到相关节点。\n\n'+'\n'.join(str(a['anchor'])+'. '+go(a)for a in sorted((a for a in A if a['anchor']),key=lambda a:a['anchor']))

for key,value in out.items():
    (ROOT/key).parent.mkdir(exist_ok=True,parents=True)
    (ROOT/key).write_text(value.rstrip()+'\n',encoding='utf-8')
template=(ROOT/'template.html').read_text(encoding='utf-8')
payload=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
assert template.count('__DATA__')==1
(ROOT/'build').mkdir(exist_ok=True)
(ROOT/'build/timeline.html').write_text(template.replace('__DATA__',payload),encoding='utf-8')
print('Timeline built:',len(A),'items')
