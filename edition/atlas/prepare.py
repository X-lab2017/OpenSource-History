"""Compose the archival layer in edition coordinates. Run from atlas."""
import os,csv,json
from pathlib import Path
os.chdir('..')
import sys
sys.path.insert(0,os.getcwd())
# Keep the proof edition's typography, including the glyph spacing of diagrams.
prefix=Path('build.py').read_text().split('fx={}\ndoc=')[0]
exec(compile(prefix,'../build.py','exec'))
A=Path('atlas/build');A.mkdir(exist_ok=True)
topics=list(csv.reader(open('topics.csv')))[1:]
left={int(r[3]) for r in topics}
starts=[24,46,76,106,144,182,228,274]
def chapter(n):return sum(n>=j for j in starts)-1
pal=['006557','9d371c','493c85','154d8a','00636c','932d3f','753556','1e4770']
tone=['0e3438','402421','2f2850','112e4e','09363d','422132','37263c','102a45']
old=['006b5d','245b82','99402d','23588c','803b61','106c61','984322','49448e']
(A/'text.json').write_text(json.dumps([text,styles,links,toc],ensure_ascii=False))
index=['076c61','2d5a85','934331','305687','804165','176c63','8b422a','454985']
dual=['00685f','285582','913d2c','30548c','883e66','00685f','893822','4a4886']
fx={};doc=fitz.open()
for n in range(1,401):
 p=doc.new_page(width=558,height=802.5)
 if n in left or n in starts or n-1 in starts or n in (1,3,400,305):continue
 i=chapter(n);b=svg(n)
 if 24<=n<312:
  b=b.replace(('#'+old[i]).encode(),('#'+pal[i]).encode())
  for fg in ('102b36','102c37','102c3a','112b37','132739','142434','142c4a','13283a','152c42','122b46','102b38','122b3b'):
   b=b.replace(('#'+fg).encode(),('#'+tone[i]).encode())
 bg=fitz.open('pdf',render(b));p.show_pdf_page(p.rect,bg,0)
 if n==2:p.draw_rect((25,597,533,752),color=None,fill=(1,1,1))
 paint(p,n)
 use=[]
 for x,y,k,dx,v in text[n]:
  if n-1 in left and y>300:continue
  if y>751:continue
  f,z,col=styles[k]
  new=col
  if n-1 not in left and col in old:new=pal[old.index(col)]
  if col in index:new=pal[index.index(col)]
  if 314<=n<=321 and col==dual[n-314]:new=pal[n-314]
  if col!=new:
   k=len(styles);styles.append([f,z,new])
  if os.getenv('SHORT_BOOK') and (n in (20,21) or n-2 in starts or n-3 in starts) and x>450 and len(v)==3 and v.isdigit():
   v=str(int(v)-8).zfill(3)
  use.append((x,y,k,dx,v))
 pdftext(p,use)
doc.save(A/('short.pdf' if os.getenv('SHORT_BOOK') else 'layer.pdf'),garbage=3,deflate=True)
