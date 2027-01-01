"""在 sampler 目录内执行。保留全书面序，另给 PDF 书签。"""
from stories import *
def bibliography(page,order):
 s=head(page,'卷末选页　／　史料索引','从故事回到原件' if page==320 else '从图解回到数据','SOURCES    /    '+str(page-319))+foot(page,'史料索引')
 for j,k in enumerate(order):
  k0,label0,d,u=sources[k-1];y=173+j*70
  s+=line(56,y,633)+box(56,y+6,50,n(k),17,'latin bold',RED)+box(105,y+5,486,label0+'　↗',16.2,'sans bold',N,url=u)
  s+=right(574,y+7,112,'回到 '+pn(pg(k0)),14,'sans bold',T,url='#e'+str(pg(k0)))+box(105,y+35,586,d,13.37,'sans',M,1.44)
 pages[page]=f'<section id="e{page}" style="background:{W}">'+s+'</section>'
bibliography(320,list(range(1,11)));bibliography(321,list(range(11,21)))
Path('stories.md').write_text('\n\n'.join(md)+'\n')
Path('sources.md').write_text('# 六篇史料与图解依据\n\n'+'\n\n'.join(f'**{n(j)}　V{pn(k)}**　[{refname}]({url})　{note0}' for j,(k,refname,note0,url) in enumerate(sources,1))+'\n')
cover,orig=out[0],out[1:]
pagepairs=[(i*2,1,v) for i,v in enumerate(['题赠与试读导航','写给读者','认识开源与三条线索','全书导览与跨篇阅读','目录　第一、二篇','目录　第三、四篇','目录　第五、六篇','目录　第七、八篇'])]
pack=[cover]+orig[:16]
for j,g in enumerate(groups):
 pagepairs.append((st[j],1,'第'+nums[j]+'篇　'+names[j]))
 pack.extend(orig[16+2*j:18+2*j])
 for v in chosen:
  if int(topics[v-1]['篇'])!=j+1:continue
  for z in range(pg(v),pg(v)+int(topics[v-1]['成书页数']),2):
   pack.extend([pages[z],pages[z+1]])
   pagepairs.append((z,2,titles[z]))
pack.extend([pages[320],pages[321]])
pagepairs.append((320,1,'卷末选页　史料与图解索引'))
out[:]=pack
css="""
@page{size:744px 980px;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:"Noto Serif CJK SC";font-kerning:normal;color:#102B36}
section{position:relative;width:744px;height:980px;margin:0;break-after:page;overflow:hidden}
.box{position:absolute}a{display:block;color:inherit;text-decoration:none}a.ext{display:inline;border-bottom:1px solid #83A19F;padding-bottom:2px}
.latin{font-family:'Jost','Noto Sans CJK SC'} .sans{font-family:'Noto Sans CJK SC'} .bold{font-weight:700}
.body{text-align:justify;line-break:strict}svg{display:block}
"""
web='<html lang="zh-CN"><head><meta charset="utf-8"><title>全球开源科技简史 · 六个代表词条试读本</title><style>'+css+'</style></head><body>'+''.join(out)+'</body></html>'

render=HTML(string=web).render()
assert len(render.pages)==57
doc=fitz.open('pdf',render.write_pdf())
assert len(doc)==57
for page in doc:
 for action in page.get_links():
  if action['kind']==4:
   dest=action['page']
   doc.xref_set_key(action['xref'],'Dest',f'[{doc[dest].xref} 0 R /XYZ 0 735 0]')

sdoc=fitz.open()
w,h=doc[0].rect.width,doc[0].rect.height
for i in range(1+len(pagepairs)):
 pgx=sdoc.new_page(width=w if i==0 else 2*w,height=h)
 for side,j in enumerate([0] if i==0 else (2*i-1,2*i)):
  pgx.show_pdf_page(fitz.Rect(w*side,0,w*side+w,h),doc,j)
for j,pag in enumerate(doc):
 pgx=sdoc[(j+1)//2];dx=w if j>0 and j%2==0 else 0
 for ln in pag.get_links():
  fr=ln['from']+(dx,0,dx,0)
  if ln['kind']==2:pgx.insert_link({'kind':2,'from':fr,'uri':ln['uri']})
  elif ln['kind'] in (1,4):
   dest=ln['page']
   pgx.insert_link({'kind':1,'from':fr,'page':(dest+1)//2,'to':fitz.Point(0,0)})
  else:print('other link',ln)
sdoc.set_metadata(dict(title='全球开源科技简史｜六个代表词条 · 跨页试读本',subject='1949—2026 · 卷首、全书目录、八篇导读与六个故事'))
sdoc.xref_set_key(sdoc.pdf_catalog(),'Lang','(zh-CN)')
sdoc.set_toc([[z,t,j+1] for j,(a,z,t) in enumerate([(None,1,'封面')]+pagepairs)])
sdoc.set_page_labels([dict(startpage=0,prefix='Cover')]+[dict(startpage=j+1,prefix=f'{v:03}-{v+1:03}') for j,(v,z,t) in enumerate(pagepairs)])
sdoc.xref_set_key(sdoc.pdf_catalog(), 'PageLayout','/SinglePage')
sdoc.save('spreads.pdf',garbage=2,deflate=True)

front=['# 全球开源科技简史','献给把办法留下来的人，也献给用它做出新东西的人。','[六个故事](stories.md) · [全书目录与拟定页码](../research/review/selection.csv)','## 写给读者']
for title,*pars in intro:
 front.extend(['### '+title]+pars)
front+=['> 柜子里一卷纸带也没少。另一个人的程序里，多了一段前人写好的办法。',f"[剑桥大学 EDSAC 档案]({ref['T001']}) · [机房操作与照片]({ref['ED']})",'## 怎样才算开源？','想象一下，你从网上下载了一款免费的记事本。你想把它改成适合左手操作的样子，再送给一位左撇子朋友。下载时没花一分钱。接下来的事，你能做吗？']
front+=['**'+a+'**　'+b for a,b in concepts]
front+=[f"判断一种许可是否符合[开源定义]({ref['OSD']})，还要读完整的条款。",'## 打开源码以后','开源让更多的人，站在更高的起点上，探索更多的可能。']
front+=['**'+a+'**　'+c for a,b,c in ls]
front+=['> 后来者把自己走过的路留给别人，今天的一种可能，就有机会成为明天更多人的起点。']
for ix,(cap,q,title,body,items,refs) in enumerate(chapters):
 front+=[f'## 第{nums[ix]}篇　{names[ix]}',yrs[ix]+'　'+q,'### '+title]+body
 front+=['　·　'.join(f"{pn(num)}　{txt}" for num,txt in items),'　·　'.join(f'[{name}]({ref[key]})' for name,key in refs)]
Path('front.md').write_text('\n\n'.join(front)+'\n')
print('已写入跨页本、卷首与八篇导读、正文和史料索引。')
