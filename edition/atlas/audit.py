"""Page ledger. Pass previous trim as argument for optional visual comparison."""
import csv,fitz,re,json,sys
from collections import defaultdict
from paper import lightfig
d=fitz.open('build/trim.pdf')
old=fitz.open(sys.argv[1]) if len(sys.argv)>1 else None
src=json.load(open('build/text.json'))[0]
links,pics,types,rows=json.load(open('build/metrics.json'))
assert len(d)==400
guide={int(row['左页']):row for row in csv.DictReader(open('guide.csv'))}
plates=defaultdict(list)
for r in csv.DictReader(open('plates.csv')):plates[int(r['page'])].append(r['subject'])
episodes=json.load(open('levels.json'))
starts=[24,46,76,106,144,182,228,274]
ends=[44,74,104,142,180,226,272,310]
clean=lambda t:re.sub(r'\s','',t)
diff=0
def render(p):return p.get_pixmap(matrix=fitz.Matrix(.4,.4)).digest
with open('review.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['书页','审阅屏','篇目或段首','编辑核对线索','画面与排版处理','读者问题或阅读线索','可见文字字符数','图版最低ppi','内部跳转数','外部跳转数','与上版缩图比较'])
 for n,p in enumerate(d,1):
  text=clean(p.get_text())
  items=[v[-1]for v in src.get(str(n),[]) if v[1]<750]
  t=' / '.join(items[:3])[:54]
  targets=[l[-1]for l in links if l[0]==n]
  dest=[v for v in targets if isinstance(v,int)]
  px=[v[-1]for v in pics if v[0]==n]
  assert len(px)==len(plates[n])
  art=' · '.join(plates[n])
  g=guide.get(n,guide.get(n-1))
  if g:
   i=g['词号'];t=i+' '+g['主题']
   check=g['核查事项']+' 见第'+g['史料页']+'页。'
   if n in guide:
    read=next(r[2]for r in rows[n-1]if r[4]=='t'and r[1]>250)
    art=art or ('测试集前八张，黑底保留像素' if n==238 else '保留示意图，图稿参数 '+g['左页图版与参数'])
   else:
    read=g['右页图题']+' '+rows[n-1][-2][2]
    art=('浅底深字，分开色块与纸面' if n in lightfig else '保留深底主图')+' · '+g['右页图题']
    if i in episodes:
     ep,stamp,dur,_=episodes[i];assert stamp in text
     art+=' · 第'+ep+'期 '+stamp+' 起 '+str(dur)+' 秒相对音量'
  elif n in [1,2,3,400]:
   t,check,art,read={1:('封面','书名与封底对照','纸带图案','从数表到程序'),2:('总览','复核各篇及附录入口','分篇色标','按问题选篇'),3:('扉页','图版署名分移各页',art,'封面纸带与实际载体怎样对应？'),400:('封底','书名、词条总数和版次月份','保留封面母题','下一位读者能解什么新题？')}[n]
  else:
   check='核对原稿段首与页码'
   read=next((a for a in items[1:] if a.endswith('？') and '，'not in a and len(a)>6),items[2] if len(items)>2 else items[0])[:45]
   if n in starts:art='篇色整页，保留时代与图案';check=items[0]+' · '+items[1]
   if n in ends or 314<=n<=321:
    assert len(dest)>=3
    art='新增三处对读定位 '+'、'.join(map(str,dest[-3:]));read=items[2]
   if n==311:check='目录实验，51 条节目链接'
   if n==313:check='与 312 页及 25 页机房照呼应';read='后来谁拿到成果，又留下什么？'
   if 326<=n<=371:
    check='史料对应词号 '+'、'.join(v['词号']for v in guide.values()if int(v['史料页'])==n)
    art='维持分篇边标和史料栏，保留外链'
   if 372<=n<=387:art='保留原件导读与对页图解';check='第%d组文献与图解'%((n-372)//2+1)
   if n>=388:check='人物查页' if n<392 else '词号与正文、史料互查';art='保留索引列宽与页码列';read='返查 '+str(len(dest))+' 处书页定位'
   art=art or ('目录页按篇章与页码查找'if len(dest)>3 else '保留原版文字区与留白')
  change=''
  if old:
   flag=render(p)!=render(old[n-1]);diff+=flag;change='变化' if flag else '一致'
   if n not in [3] and not g:
    missing=[s for s in old[n-1].get_text().splitlines() if len(clean(s))>6 and clean(s).replace('—','-')not in text.replace('—','-') and '图版出处'not in s]
    assert not missing,(n,missing)
  w.writerow([n,n//2+1,t,check,art,read,len(text),min(px,default=''),len(dest),len(targets)-len(dest),change])
print(sum(bool(v)for v in plates.values()),len(lightfig),'changed thumbnails:',diff)
