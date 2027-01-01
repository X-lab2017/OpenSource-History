"""Build a self-contained offline atlas with no third-party scripts."""
from catalog import *
assert validate()
payload={**data,'index':{i:[t['title'],src(i)] for i,t in {**T,**D}.items()},'eras':[[e['start'],e['end'],e['title']] for e in timeline['eras']],'koha':K}
html=(ROOT/'atlas.template.html').read_text(encoding='utf-8')
out=ROOT/'build'/'全球开源演化关系图谱.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html.replace('/*PAYLOAD*/',json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')),encoding='utf-8')
print(out)
