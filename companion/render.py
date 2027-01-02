"""Fixed-page Chinese typography. No parent PDF required."""
import fitz, weasyprint, json, html, re, sys, os
from pathlib import Path
from fontTools.ttLib import TTFont
os.chdir(Path(__file__).resolve().parent)
def read(p):return json.loads(Path(p).read_text())
css="""@page{size:595.5pt 842.25pt;margin:0}body{margin:0}section{position:relative;break-after:page;height:842.25pt;width:595.5pt}section:last-child{break-after:auto}i{position:absolute;line-height:1;white-space:pre;transform-origin:left center;font-style:normal;font-kerning:none;font-variant-ligatures:none}"""
widths={}
for f in ['A','AB','S','SB','D']:
 family='DejaVu Sans Mono' if f=='D' else 'Noto '+('Serif' if f.startswith('S') else 'Sans')+' CJK SC'
 name=family.replace(' ','').replace('SC','')+('-Bold' if 'B' in f else '-Regular')
 font=TTFont('/usr/share/fonts/opentype/noto/'+name+'.ttc',fontNumber=2) if f!='D' else TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')
 widths[f]={chr(k):font['hmtx'][v][0]/font['head'].unitsPerEm for k,v in font.getBestCmap().items()}
 css+='.'+f+'{font-family:"'+family+'";font-weight:'+('700' if 'B' in f else '400')+'}'
def length(t,f,z):return sum(widths[f].get(c,1) for c in t)*z
def line(x,y,w,z,f,c,t):
 if not t.strip():return ''
 r=w/length(t,f,z) if w else 1
 top=y-z*(.9325 if f[0]=='S' else .936 if f[0]=='A' else .846)
 return f'<i class="{f}" style="left:{x}pt;top:{top:.3f}pt;font-size:{z}pt;color:#{c};transform:scaleX({r:.6f})">{html.escape(t)}</i>'
def render(pages,toc,output):
 src='<meta charset=utf-8><style>'+css+'</style>'+''.join('<section>'+''.join(line(*s) for s in p['lines'])+'</section>' for p in pages)
 data=weasyprint.HTML(string=src).write_pdf()
 doc=fitz.open('pdf',data)
 assert len(doc)==len(pages)
 for i,p in enumerate(pages):
  page=doc[i]
  if 'svg' in p:
   svg=fitz.open('svg',p['svg'].encode())
   bg=fitz.open('pdf',svg.convert_to_pdf())
   page.show_pdf_page(page.rect,bg,0,overlay=False)
  else:
   page.draw_rect(page.rect,color=None,fill=(1,.992,.969),overlay=False)
   for rect,col in p['rules']:page.draw_rect(fitz.Rect(rect),fill=fitz.sRGB_to_pdf(int(col,16)),color=None,overlay=True)
  for box,target,offset in p['links']:
   rect=fitz.Rect(box)
   if isinstance(target,int):page.insert_link(dict(kind=1,page=target-1,to=fitz.Point(0,offset),**{'from':rect}))
   else:page.insert_link({'kind':2,'uri':target,'from':rect})
 if toc:doc.set_toc(toc)
 doc.set_metadata(dict(title='开源究竟改变了什么——人类创新组织方式的演化与开源创新的基本原理',author='王伟',subject='全书精修评审本',keywords='开源，人工智能，社会创新能力，知识积累'))
 doc.save(output,garbage=4,deflate=True)
