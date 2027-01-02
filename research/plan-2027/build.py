from pathlib import Path
import re,csv,html,collections,fitz
N=Path('../../narrative')
read=lambda p:Path(p).read_text(encoding='utf-8-sig')
base='https://github.com/X-lab2017/OpenSource-History/blob/main/'
L=lambda url,t:f'<a href="{html.escape(url)}">{t}</a>'
S=dict(re.findall(r'## (S\d+)　(.+)',read('../ideas/studies.md')))
C=dict(re.findall(r'\[(C\d+)　([^\]]+)',read('../practice/README.md')))
G=re.findall(r'^## (.+?)　(.+)',read(N/'guide.md'),re.M)
T={i[1]:re.findall(r'\[(T\d+)\]',line) for line in read(N/'sources.md').splitlines() if (i:=re.match(r'\| \[(\d{3}) ',line))}
q=read('questions.txt').splitlines()
D=[];P=[];A=['更多的人','更高的起点','更多的可能']
for j in range(1,9):
 lines=read(N/f'0{j}.md').splitlines()
 P.append((lines[0][2:],lines[4].replace(' ','')))
 for row in read(N/f'p{j}.tsv').splitlines():
  i,y,t,h,m,d,a,v,w,r,u=row.split('\t')
  k,b=q[len(D)].split(' ',1)
  D.append((i,j,y,t,G[int(d)-1][0],A[int(a)-1],m,b,','.join(T[i]),'S'+k[:2],'C'+k[2:],r,u,h))
assert len(D)==len(set(x[6] for x in D))==len(set(x[7] for x in D))==120
assert [int(x[0]) for x in D]==list(range(1,121))
with open('topics.csv','w',encoding='utf-8-sig') as f:
 z=csv.writer(f);z.writerow('题号 篇 年 题名 学科 主线 命题 核查问题 年表 思想史对读 实践史对读 史料 链接 叙事'.split());z.writerows(D)
pages=[];toc=[]
def page(kind,s,mark=None):
 n=len(pages)+1
 if mark:toc.append([1,mark,n])
 pages.append(f'<section id="p{n}"><header>全球开源科技简史 <b>{kind}</b></header>{s}<footer>{L("#p2","总目　↗")}　　 X-LAB　 /　 选题研究　　 1949 — 2026 <b>{n:03}</b></footer></section>')
def heading(tag,title):return f'<label>{tag}</label><h2>{title}</h2>'
def line(a,b,c):return f'<div class="row"><em>{a}</em><strong>{b}</strong><span>{c}</span></div>'
page('研究评审稿',"""<div class="cover"><label>X-LAB　 /　 OPEN SOURCE HISTORY</label><h1>全球开源科技简史</h1><h3>学科体系、核心命题与全书选题规划</h3><div class="bar"></div><h2>一项成果离开原作者以后，<br>谁还能接着做？</h2><p>更多的人　　 更高的起点　　 更多的可能</p><br><br>八个时期　 /　 十个学科　 /　 120 个核心词条<br>2027 年 1 月 2 日</div>""",'封面')
start=[9,14,21,28,37,46,57,68]
s=heading('CONTENTS　 /　 阅读导航','从一个问题读到八段历史')+line('03—07','总论与比较研究','交接、验证、探索与传承')+line('08','十个学科的分工','问题、题量与代表词条')
for j,(t,yr) in enumerate(P):s+=line(f'{start[j]:02}　↗',L('#p'+str(start[j]),t),yr)
page('全书目录',s+line('77—79','证据与评审','交叉检验、文献与校读')+'<p>每篇先读篇首的历史判断和选题目录，再看每题的故事、命题和核查问题。点击题名可进入仓库正文，点击史料名可查原件或研究。</p>','目录')
ess=read('essays.txt').splitlines()
for j in range(5):
 t,*v=ess[6*j:6*j+6];page('总论　 /　 '+str(j+1),heading('研究视角　 /　 0'+str(j+1),t)+''.join(f'<p class="{"hi" if k==3 else ""}">{x}</p>' for k,x in enumerate(v)),t)
s=heading('学科体系　 /　 10 个观察角度','同一段历史，十种追问')
for d,a in G:
 ids=[x[0] for x in D if x[4]==d];s+=line(f'{len(ids):02} 题',d,a+'　'+ ' · '.join(ids[:2]))
page('学科体系',s+'<p>按主要问题归类，每题只计一次。右栏列出两道入门题。按主线统计，更多的人 41 题，更高的起点 41 题，更多的可能 38 题。</p>','学科体系')
for j,(t,yr) in enumerate(P):
 assert len(pages)+1==start[j]
 group=[x for x in D if x[1]==j+1]
 z,f,g=read('periods.txt').splitlines()[j].split('|')
 s=heading(yr,t)+f'<h3>{z}</h3><p>{f}</p><p class="hi">{g}</p><div class="cols">'
 for k,x in enumerate(group):s+=f'<div>{L("#p"+str(start[j]+1+k//2),x[0]+"　"+x[3])}</div>'
 page('篇首　 /　 '+str(len(group))+' 题',s+'</div>',t)
 for k in range(0,len(group),2):
  s=''
  for i,_,y,title,d,a,m,b,ts,si,ci,r,u,h in group[k:k+2]:
   ref=L(base+'narrative/0'+str(j+1)+'.md#n'+i,title)
   s+=f'<article><label>{i}　　 {y} 年　　/　　{d}　　 ·　　 {a}</label><h3>{ref}</h3><p>{h}</p><div class="claim">{m}</div><div class="test">核查　{b}</div><small>史料　{L(u,r)} ↗　　{ts or "年表外补题"}<br>对读　{L(base+"research/ideas/studies.md#"+si.lower(),si+" "+S[si])}　 /　{L(base+"research/practice/cases.md#"+ci.lower(),ci+" "+C[ci])}</small></article>'
  page(t,s);toc.append([2,group[k][0]+'—'+group[k+1][0]+'　'+group[k][3]+' / '+group[k+1][3],len(pages)])
for l in read('end.txt').strip().split('\n\n'):
 title,*v=l.splitlines()
 page('研究附录',heading('核查与延伸阅读',title)+''.join('<p>'+ (L(x.split('|')[1],x.split('|')[0]+' ↗')+'　'+x.split('|')[2] if '|' in x else x)+'</p>' for x in v),title)
from weasyprint import HTML
HTML(string="<meta charset=utf-8><style>"+read("style.css")+"</style>"+"".join(pages)).write_pdf("proof.pdf")
pdf=fitz.open('proof.pdf');assert len(pdf)==79;pdf.set_toc(toc);pdf.set_metadata({'title':'全球开源科技简史：学科体系、核心命题与全书选题规划'});pdf.save('全球开源科技简史_学科体系、核心命题与全书选题规划_120题评审版.pdf',garbage=4,deflate=True)
print(len(pdf),len(toc),sum(len(p.get_links()) for p in pdf),sum(bool(x[8]) for x in D))
