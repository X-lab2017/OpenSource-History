"""Rebuild the human-readable edition and T/D lookup from the two JSON sources."""
from catalog import ROOT, data, timeline, E, S, B, Q, H, P, T, index, inverted, links, direct
from pathlib import Path
import csv
import re

def save(name, lines):
    content='\n\n'.join(lines).rstrip()+'\n'
    (ROOT/name).write_text(content,encoding='utf-8')

def url(k):
    stem={'D':'references','S':'studies','E':'periods','Q':'debates','P':'people','H':'hypotheses','T':'timeline-index'}
    return stem[k[0]]+'.md#'+k.lower()

def xy(k,alias=''):
    return f"[{alias or k}]({url(k)})"

def fmt(s):
    return re.sub(r'[DT]\d{3}',lambda m:xy(m[0]),s)

def at(k):
    return f'<a id="{k.lower()}"></a>'

def line(d):
    return ' · '.join(map(xy,d))

def head(s):
    return ['# '+s,'[研究目录](README.md) · [联合年表](../../timeline/README.md) · [年表反查](timeline-index.md) · [文献](references.md)']

def raw(k):
    return f'../../timeline/chapters/{index[k]["era"]:02d}.md#{k.lower()}'

chap=head(data['title'])
chap[1]='[全库目录](../../README.md) · [联合年表](../../timeline/README.md) · [编校说明](editing.md)'
chap+=['评审稿 '+data['version']+'　/　'+data['date']+'　/　关联联合年表 '+data['timeline'],
       ' · '.join(['[八段历史](periods.md)','[专题](studies.md)','[文献](references.md)','[争论](debates.md)','[命题](hypotheses.md)','[人物](people.md)','[年表反查](timeline-index.md)','[文献关系](lineage.md)'])]
for k,v in data['intro']:chap+=['## '+k,v]
chap+=['## 选读专题']
rs=['| 学科视角 | 研究问题 | 文献起点 |','|---|---|---|']
for j,s in enumerate(S):
    rs.append('| '+s['field']+' | '+xy(s['id'],s['title'])+' | '+xy(s['readings'][0])+' |')
chap+=['\n'.join(rs),'## 编选与证据']
for k,v in data['method']+data['end']:
    chap+=['**'+k+'**　'+fmt(v.replace('页脚可随时返回目录。','').replace('第 104 至 109 页','[文献关系考证](lineage.md)'))]
chap+=['[结构化底稿](data.json) · [关联数据 CSV](crosswalk.csv) · [生成与核验方法](editing.md)']
save('README.md',chap)

a=head('八段历史')
for z in E:
    k=z['id'];a+=[at(k),'## '+z['span']+'　'+z['title'],line(z['events'])]
    a+=list(map(fmt,z['body']))+['**'+z['caption']+'**　'+fmt(z['boundary']),'选读　'+line(z['readings'])]
save('periods.md',a)
a=head('十个学科视角与三十个专题')
for s in S:
    k=s['id'];a+=[at(k),'## '+k+'　'+s['title'],s['field']+'　/　'+s['concept'],' → '.join(s['steps'])]
    a+=list(map(fmt,s['body']))+['**再往前问一步**　'+fmt(s['test']), '文献　'+line(s['readings'])+'　　年表　'+line(s['events'])+'　　参读　'+line(s['related'])]
save('studies.md',a)
a=head('文献与原件')
a+=['● 为同一作品或相应事件的记录，○ 为主题对读。点 T 号可查其余对读资料，再从年表反查页回到原始记录。题名链接通向原件、档案或书目。']
for j,d in enumerate(B):
    if j%5==0:a+=['## '+S[j//5]['concept']+'　'+xy(S[j//5]['id'])]
    k=d['id']
    a+=[at(k),'### '+k+'　['+d['title']+']('+d['url']+')',d['author']+'　/　'+d['year']+'　/　'+d['edition'],d['category']+' · '+d['access']+'　'+d['note'],
        '　'.join(('● ' if li['relation'].startswith('同一') else '○ ')+xy(li['event']) for li in d['links'])]
save('references.md',a)
a=head('十二组争论')
for q in Q:
    a+=[at(q['id']),'## '+q['id']+'　'+q['title'],'**A**　'+q['first'],'**B**　'+q['second'],'**怎样判断**　'+fmt(q['test']),line(q['events']+q['readings'])]
save('debates.md',a)
a=head('两个研究命题与拟议检验')
for h in H:
    a+=[at(h['id']),'## '+h['title'],'**'+h['label']+'**']+list(map(fmt,h['body']))+['**'+h['key']+'**　'+h['text'],line(h['events']+h['readings'])]
save('hypotheses.md',a)
a=head('人物索引')
for i,p in enumerate(P):
    if i%10==0:a+=['## '+data['groups'][i//10]]
    a+=[at(p['id']),'**'+p['id']+'　'+p['name']+' · '+p['latin']+'**　'+p['note']+'　'+line([p['document'],p['event']])]
save('people.md',a)
a=head('文献关系考证')
a+=['下列关系以可定位的引用、文本沿革与回应为据。箭头只标明阅读方向，具体含义见各条。']
for i,g in enumerate(data['lineage']):
    a+=['## '+g['title']]
    for j,z in enumerate(g['rows']):
        k=f'L{3*i+j+1:02d}'
        a+=[at(k),'### '+k+'　'+z['title'],xy(z['origin'])+' → '+xy(z['response'])+'　'+z['relation'],fmt(z['comment']),'核对位置　['+z['locator']+']('+index[z['response']]['url']+')']
save('lineage.md',a)
a=head('联合年表反查')
a+=[f'覆盖 {len(T)} 条年表记录。共 {links} 处文献联系，其中 ● 同一作品或事件记录 {direct} 处，○ 主题对读 {links-direct} 处。旧页对应联合年表 1.0。点标题回到原条目，点编号查文献。']
with (ROOT/'crosswalk.csv').open('w',encoding='utf-8',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['event_id','year','timeline_page','document_id','relationship','study_id'])
    for t in T:
        key=t['id'];reg=inverted[key]
        if t==next(row for row in T if row['era']==t['era']):
            a+=['## '+E[t['era']-1]['span']+'　'+E[t['era']-1]['name']]
        a+=[at(key),f"**{key}　{t['year']}　[{t['title']}]({raw(key)})**　旧页 {t['page']}　"+'　'.join(('● ' if flag else '○ ')+xy(d) for d,flag in reg)]
        for k,direct_flag in reg:
            out.writerow([key,t['year'],t['page'],k,'同一文献或事件记录' if direct_flag else '主题对读',S[(int(k[1:])-1)//5]['id']])
save('timeline-index.md',a)
print('Updated study pages and crosswalk.csv')
