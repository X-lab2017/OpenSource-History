from pathlib import Path
import fitz,json
d=fitz.open('build/trim.pdf')
links,pics,stats,rows=json.load(open('build/metrics.json'))
assert len(d)==400 and len(pics)==len(list(__import__('csv').DictReader(open('plates.csv'))))
for sp in (False,True):
 out=fitz.open()
 def num(n):return n//2 if sp else n-1
 def shift(n):return 500 if n%2 and n!=1 else 0
 for n in range(1,401):
  if sp:
   x=shift(n);y=0
   if not x:p=out.new_page(width=500 if n in [1,400] else 1000,height=700)
  else:
   p=out.new_page(width=595.276,height=841.89)
   x=47.638+(7 if n%2 else -7);y=70.945
  p.show_pdf_page(fitz.Rect(x,y,x+500,y+700),d,n-1)
 if sp:
  for n,x,y,w,h,u in links:
   x+=shift(n);r=fitz.Rect(x,y,x+w,y+h)
   args=dict(kind=1,page=num(u),to=fitz.Point(shift(u),0)) if type(u)==int else dict(kind=2,uri=u)
   out[num(n)].insert_link(dict(args,**{'from':r}))
 name='spread' if sp else 'print'
 out.set_toc([[i,v,num(n)+1]for i,v,n in d.get_toc()])
 out.set_metadata({'title':'全球开源科技简史 · '+('跨页评审版' if sp else 'A4 单页打印版'),'author':'王伟','subject':'1949—2026　第一部　知识与创新'})
 out.save('build/'+name+'.pdf',garbage=3,deflate=True);out.close()
