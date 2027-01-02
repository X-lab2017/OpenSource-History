"""Generate a proof wrap, using the measured spine in millimetres. No bleed."""
from pathlib import Path
import fitz,sys
mm=float(sys.argv[1]);assert 8<=mm<=80
w=mm*72/25.4
d=fitz.open('build/trim.pdf')
o=fitz.open();p=o.new_page(width=1000+w,height=700)
p.draw_rect(p.rect,fill=(16/255,35/255,54/255),color=None)
for x,j in [(0,399),(500+w,0)]:p.show_pdf_page(fitz.Rect(x,0,x+500,700),d,j)
ink=(.98,.97,.93);jade=(.53,.91,.8)
def letter(t,y,size,c):
 font=fitz.Font(fontfile=next(Path('build').glob('t*.otf')).as_posix())
 tw=fitz.TextWriter(p.rect);tw.append((500+w/2-font.text_length(t,fontsize=size)/2,y),t,font=font,fontsize=size)
 tw.write_text(p,color=c)
for n,t in enumerate('全球开源科技简史'):letter(t,140+n*36,min(24,w*.64),ink)
for n,t in enumerate('王伟'):letter(t,520+n*22,min(14,w*.57),ink)
for j,col in enumerate(['184B70','237F9C','58C3B8','C6EACD','F5BD4F','EC6342']):
 p.draw_rect((500,592+j*7,500+w,597+j*7),color=None,fill=tuple(b/255 for b in bytes.fromhex(col)))
for x in [500,500+w]:p.draw_line((x,0),(x,700),color=(.15,.28,.34),width=.4)
o.save('build/jacket.pdf',deflate=True,garbage=3)
