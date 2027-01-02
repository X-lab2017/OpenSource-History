import fitz,json,itertools
d=fitz.open('build/master.pdf');raw=fitz.open('build/raw.pdf')
links,pics,toc=json.load(open('build/master.json'))
assert len(d)==320 and len(pics)==140
b=3*72/25.4
def bleed(out,src,j):
 p=out.new_page(width=500+b*2,height=700+b*2)
 p.set_trimbox(fitz.Rect(b,b,b+500,b+700));p.set_bleedbox(p.rect)
 pix=src[j].get_pixmap()
 for side in range(4):
  h=side<2;hi=side%2
  def edge(k):return pix.pixel(k,699*hi) if h else pix.pixel(499*hi,k)
  idx=0
  for col,group in itertools.groupby(range(500 if h else 700),key=edge):
   z=idx+len(list(group));s=b+idx-.1;t=b+z+.1
   if not idx:s=0
   if z==(500 if h else 700):t+=b
   a=hi*((700 if h else 500)+b)
   p.draw_rect((s,a,t,a+b+.1) if h else (a,s,a+b+.1,t),color=None,fill=tuple(v/255 for v in col))
   idx=z
 p.show_pdf_page(p.trimbox,src,j)
def save(out,name,title,bookmarks):
 out.set_toc(bookmarks);out.set_metadata(dict(title='全球开源科技简史 · '+title,author='王伟',subject='1949—2026　第一部　知识与创新'))
 out.save('build/'+name+'.pdf',garbage=3,deflate=True);print(name,len(out),flush=True);out.close()
out=fitz.open()
for j in (0,327):bleed(out,raw,j)
save(out,'cover','封面与封底分面样',[[1,'封面',1],[1,'封底',2]])
out=fitz.open()
for j in range(320):bleed(out,d,j)
save(out,'factory','书芯单页打样',toc)
out=fitz.open()
def num(n):return n//2+1
def shift(n):return 500 if n%2 and n!=1 else 0
def cover(j):out.new_page(width=500,height=700).show_pdf_page(fitz.Rect(0,0,500,700),raw,j)
cover(0)
for n in range(1,321):
 x=shift(n)
 if not x:p=out.new_page(width=500 if n in [1,320] else 1000,height=700)
 p.show_pdf_page(fitz.Rect(x,0,x+500,700),d,n-1)
cover(327)
for n,x,y,w,h,u in links:
 x+=shift(n);r=fitz.Rect(x,y,x+w,y+h)
 args=dict(kind=1,page=num(u),to=fitz.Point(shift(u),0)) if type(u)==int else dict(kind=2,uri=u)
 out[num(n)].insert_link(dict(args,**{'from':r}))
save(out,'reader','对页评审',[[1,'封面',1]]+[[i,v,num(n)+1]for i,v,n in toc]+[[1,'封底',163]])
