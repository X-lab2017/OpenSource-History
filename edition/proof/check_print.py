"""Run after build.py and check.py from edition."""
from pathlib import Path
import fitz,csv,re
def read(name):
 with open(name)as f:return list(csv.DictReader(f))
pdf=fitz.open(next(Path('build').glob('*打印版.pdf')))
assert len(pdf)==400
fonts=set()
bounds=[]
for n,p in enumerate(pdf,1):
 assert abs(p.rect.width-595.276)<.01 and abs(p.rect.height-841.89)<.01 and not p.rotation,n
 assert not p.get_links() and not list(p.annots()),n
 fonts.update(x[0] for x in p.get_fonts(full=True))
 pix=p.get_pixmap(matrix=fitz.Matrix(0.65,0.65),colorspace=fitz.csGRAY)
 assert min(pix.samples)<198 and max(pix.samples)>200,n
 bb=fitz.Rect()
 for b in p.get_text('blocks'):
  if b[6]==0:bb.include_rect(fitz.Rect(b[:4]))
 bounds.append([bb.x0,bb.y0,p.rect.width-bb.x1,p.rect.height-bb.y1])
 assert min(bounds[-1])>=0,n
assert all(len(pdf.extract_font(i)[3])>0 for i in fonts)
print('A4',len(pdf),'embedded fonts',len(fonts),'text margins in points',*[round(min(t),2)for t in zip(*bounds)])
facts=read('proof/facts.csv')
topics=read('topics.csv')
assert len(facts)==len(topics)==120
for row,t in zip(facts,topics):
 assert row['词号']==t['编号'] and row['正文']==t['正文'] and row['词条']==t['词条']
 assert row['核对事项'] and row['依据'].startswith('http')
heard=read('revision/listening-log.csv')
assert len(heard)==20 and len(set(l['节目'] for l in heard))==16
for l in heard:
 assert l['核听开始']<=l['建议起听']<l['核听结束'] and len(l['文件SHA256'])==64
 t=topics[int(l['词号'])-1]
 for p in (int(t['正文'])+1,int(t['史料选读'])):
  assert l['建议起听'] in pdf[p-1].get_text(),(l,p)
assert 'Walker' in pdf[281].get_text() and 'Valkey' in pdf[282].get_text()
print('PASS print / 120 fact records / 20 listening entries in body and notes')
