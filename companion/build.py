from render import *
os.makedirs('build',exist_ok=True)
orig={x['id']:x for f in sorted(Path('plates').glob('*.jsonl')) for x in map(json.loads,f.read_text().splitlines())}
def new(i):return i+sum(n for end,n in [(36,2),(41,2),(78,2),(106,2),(114,3),(147,1)] if i>end)
sources=read('sources.json')
edits=read('edits.json')
pages={}; titles={}; main='162f3b';green='00675d';blue='355762'
def put(p,x,y,t,z=14.8,f='S',c=main,w=0,target=None):
 width=length(t,f,z)
 if not w:w=min(width,547.5-x)
 if w<width*.87: print('tight',p.get('id'),t[:16],round(w/width,2))
 p['lines'].append([x,y,w,z,f,c,t])
 if target:p['links'].append([[x,y-z,x+w,y+z*.25],target,0])
def row(p,keys,x,y,z=10.3):
 for k in keys.split():
  title,link=(f'第 {k} 页',int(k)) if k.isdigit() else sources[k][:2]
  title+=' ↗';put(p,x,y,title,z,'AB',green,target=link);x+=length(title,'AB',z)+17
 assert x<568,(x,keys)
def replace(p,j,t,keep=False):
 s=p['lines'][j];s[-1]=t
 if not keep:s[2]=min(547.5-s[0],length(t,s[4],s[3]))
def adjust(i,p):
 n=new(i)
 for link in p['links']:
  if isinstance(link[1],int):link[1]=new(link[1])
 for j,s in enumerate(p['lines']):
  t=s[-1]
  if t.endswith('/　148'):replace(p,j,f'{n:02}　/　160',True)
  elif t==f'{i:03}' and s[0]>490 and (s[1]<70 or i==148):replace(p,j,f'{n:03}',True)
  elif i==3 and re.fullmatch(r'\d{3}',t):replace(p,j,f'{new(int(t)):03}',True)
  elif i==3 and j>=47 or i in [121,122] and re.fullmatch(r'\d+ ↗',t):
   replace(p,j,re.sub(r'\d+',lambda m:str(new(int(m[0]))),t),True)
  elif (i in [23,24,25,38,41,92,116,122] and re.search(r'第 *\d+ *页',t)) or (i==119 and j in [12,16,20,26,30,35,39,43]):
   replace(p,j,re.sub(r'\d+',lambda m:str(new(int(m[0]))) if int(m[0]) in [38,41,56,70,73,75,77,82,92,103,104,115,116,119] else m[0],t),True)
 for j,t in edits.get(str(i),{}).items():replace(p,int(j),t,i==1)
 if i==3:
  p["links"]=[v for v in p["links"] if not (v[0][1]>620 and v[0][1]<731 and v[0][2]-v[0][0]>460)]
  put(p,374,665,'作者后记　123 ↗',11.5,'AB',green,target=123)
  put(p,374,721,'百科与原件　159 ↗',11,'AB',green,target=159)
 extra={4:'astro astro1',6:'Regression_testing 114',20:'The_Mother_of_All_Demos 123',23:'Noto_fonts 126',36:'214.4586 219.4668',39:'Transactive_memory 240.2152',41:'tea paper',49:'web cern 45',52:'RISC-V 57',76:'136.1482 201.4156',79:'Redis 88',88:'OpenMRS 38',107:'Wikidata data 116'}
 if i in extra:row(p,extra[i],48,711,10.1)
 if i in [29,57,68,92,95,106]:
  keys={29:'246.4073 113',57:'156.2368 31.1064',68:'104.3293 check 45',92:'97.4689 137.683',95:'red list 175.2390 84',106:'201.4156 243.4603'}[i]
  row(p,keys,48,709,10.1)
 pages[n]=p
for i,p in orig.items():adjust(i,p)
def wrap(t,f,z,w):
 parts=[];a=''
 for token in re.findall(r"[a-zA-Z0-9]+(?:[.·-][a-zA-Z0-9]+)*|.",t):
  if length(a+token,f,z)>w and a:
   take=''
   if token in '。？！：、，；”）】》…％' or a[-1] in '（《“【':take=a[-1];a=a[:-1]
   parts.append(a.rstrip());a=take
  a+=token if a or token!=' ' else ''
 if a.strip():parts.append(a.rstrip())
 return parts
def base(n,k,title):
 p={'id':n,'lines':[],'rules':[],'links':[]}
 head=next(t for end,t in [(10,'序章　／　人类与人工智能'),(48,'第三章　／　有了 AI，人还学到了什么'),(88,'第六章　／　机器起草，谁来把关'),(116,'第八章　／　下一代从哪里出发'),(122,'结语　／　跨越一代人的创造'),(125,'作者后记　／　一本书是怎样积累起来的'),(159,'资料附录　／　公共知识库') ] if n<=end)
 put(p,48,42,'开源究竟改变了什么',10.5,'A',blue,target=3)
 put(p,547.5-length(head,'AB',10.5),42,head,10.5,'AB',green)
 for y in [53,784]:p['rules'].append(([48,y,547.5,y+.85],'95afab'))
 put(p,48,86,k,11.6,'AB',green);put(p,48,126,title,24.8,'SB')
 for x,label,to in [(48,'目录',3),(119,'开源与 AI',112),(212,'原理',119),(284,'查阅',133),(355,'文献',134),(422,'后记',123)]:put(p,x,806,label+'　↗',9.8,'A',blue,target=to)
 put(p,490,806,f'{n:02}　/　160',10.1,'AB',green)
 titles[n]=title;return p
def make(n,k,title,body):
 note=next(t[2:] for t in body if t.startswith('~'))
 keys=next((t[2:] for t in body if t.startswith('@')),'')
 for z in [15.4,15.15,14.9,14.65,14.4,14.1,13.8,13.5,13.2]:
  p=base(n,k,title);y=144
  for j,s in enumerate(body):
   if s.startswith(('~','@')):continue
   q=s.startswith('> ');h=s.startswith('## ')
   f,size,c,indent=('AB',z+1,green,0) if h else ('SB',z+1.6,main,18) if q else ('A',z+.6,blue,0) if not j else ('S',z,main,0)
   ss=wrap(s[3:] if h else s[2:] if q else s,f,size,499-indent*1.7)
   if q or h:y+=3
   if q:p['rules'].append(([48,y,51,y+len(ss)*size*1.58+4],'e8a43e'))
   for t in ss:
    put(p,48+indent,y+size,t,size,f,c);y+=size*(1.5 if h else 1.62)
   if j==0:p['rules'].append(([48,y+3,547,y+3.8],'bed0cc'));y+=10
   y+=4 if h else 9
  if y<=725:break
 assert y<=725,(n,y)
 print(n,round(y),z)
 p['rules'].append(([48,730,547,730.8],'bed0cc'))
 for j,t in enumerate(wrap(note,'A',10.3,499)):
  assert j<2
  put(p,48,748+j*14,t,10.3,'A',blue)
 row(p,keys,48,777,9.7)
 pages[n]=p
for m in Path('revision.md').read_text().split('\n# '):
 n,k,title=m.splitlines()[0].removeprefix('# ').split(' | ')
 make(int(n),k,title,[s for s in m.splitlines()[1:] if s.strip()])
p=base(159,'延伸阅读　／　沿着出处读','从一则条目，走回一件事')
put(p,48,160,'左列是正文页码。点开每个问题下的入口，先读概要，再查支撑这句话的记录。',13.4,'A',blue)
for j,(num,t,keys) in enumerate([
 ('004','天文软件能做什么？最初来信的人遇到了什么？','astro astro1 4'),
 ('043','茶馆怎样招待新人？寄了请柬，后来有多少人回来？','tea paper 43'),
 ('044','一篇获奖者传记，公布奖项以前经历了什么？','donna foundation check 44'),
 ('053','把网页和服务器程序分开看，声明覆盖了哪一件？','web cern 53'),
 ('072','十个网页给出同一日期，能算十份独立的证据吗？','history perma talk 72'),
 ('101','谁还没被写进百科？一张清单可以怎样交给下一位？','red list data 101'),
 ('123','同一段经验怎样走进书稿？下一位读者怎样改正它？','44.2774 44.2830 123')]):
 y=201+69*j
 put(p,48,y,num,12,'AB',green,target=int(num));put(p,91,y,t,14.1,'SB')
 row(p,keys,91,y+24,10.9);p['rules'].append(([48,y+40,547,y+40.75],'bfd1cc'))
for j,t in enumerate(wrap('英文维基百科的“红链女性”计划把尚待撰写的人物条目列成清单。其中一些由程序根据维基数据定期更新。读者可以先查名字，再查陈述所附的限定条件与来源。清单上出现一个名字，离写成一篇有独立证据的传记，还有一段路。','S',12.5,499)):put(p,48,686+19*j,t,12.5)
put(p,48,769,'资料核至 2027 年 1 月 2 日。百科页面会更新。播客按公开转写与章目定位，引用原话请以录音为准。',9.7,'A',blue)
pages[159]=p
toc=[]
for level,t,i in read('toc.json'):
 n=new(i)
 if level==1:toc.append([1,t,n])
for n in range(1,161):
 if n==123:toc.append([1,'作者后记　一本书是怎样积累起来的',123])
 if n==159:toc.append([1,'公共知识库与原件',159])
 if n in titles:t=titles[n]
 else:
  p=pages[n];t=next((t.split('　',1)[-1] for l,t,i in read('toc.json') if l==2 and i==p['id']),'封面')
  if p['id'] in [107]:t=p['lines'][3][-1]
 if n!=1:toc.append([2,f'{n:03}　{t}',n])
toc.sort(key=lambda r:(r[2],r[0]))
Path('build/proof.md').write_text('\n\n'.join('## %03d\n'%i+'\n'.join(s[-1] for s in pages[i]['lines']) for i in range(1,161)))
if '--check' not in sys.argv:render([pages[i] for i in range(1,161)],toc,'build/book.pdf')
