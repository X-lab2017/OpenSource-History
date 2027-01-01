"""从同一套正文生成网页阅读稿、编审表和索引。"""
from volume import *
from urllib.parse import unquote
import re
def save(name,paras):
 (root/name).write_text('\n\n'.join(paras)+'\n',encoding='utf-8')
def link(t,u):
 return '['+t.replace('|','｜')+'](<'+u+'>)'
def cite(k):return link(*ref(k))
def writetable(filename,tab):
 with (root/filename).open('w',encoding='utf-8-sig',newline='')as f:
  csv.writer(f,lineterminator='\n').writerows(tab)
def file(i):return f'{i+1:02}.md'
which={int(t[0]):i for i,g in enumerate(stories)for t in g}
def entry(x):
 n=int(x);return f'[{n:03} {topic(n)}]({file(which[n])}#n{n:03})'
def group(src):return '　→　'.join(entry(x)for x in src)
def keyname(t):return unquote(t[8].split('/wiki/')[1]).replace('_',' ')
nav='[全书目录](README.md)　·　[跨篇阅读](paths.md)　·　[120 题资料索引](sources.md)　·　[学科与三条主线](guide.md)'
first=['# 全球开源科技简史 · 从程序共享到人工智能',nav,'## 写给读者　如果你想改一改浏览器',*opening,cite(34),'## 序章　开源是在哪一天诞生的？',*before,'　·　'.join(cite(k)for k in [33,35]),'### 一项发明离开原作者以后',bridge]
for j,s in enumerate(frontlines):first+=['**'+threads[j]+'**　'+s+'　'+entry([61,35,80][j])]
save('start.md',first+['[进入第一篇　人们为什么分享程序 →](01.md)'])
refsheet=['# 百科主题与补充史料',nav,'以'+link('维基百科《自由和开源软件史》',wiki)+'为叙事起点。每条均附可查阅的相关百科主题和一份重点史料。百科主题可以是所属组织、上位概念或相邻事件。部分档案是后来回忆或研究，所附原件可按题目和日期复核。旧年表只用于追溯原有研究线索。']
guide=['# 从十个学科再读这段历史',nav]
for j,(q,txt,n,m)in enumerate(studies):guide+=['## '+fields[j]+'　'+q,txt,group([n,m])]
guide+=['## 三条线索的交会','同一件事经常改变不止一个条件。下面按各题最想让读者看见的变化归类。']
for j,n in enumerate(threads):
 guide+=['### '+n,frontlines[j],'\n'.join('- '+entry(t[0])+'　'+t[4]for t in allrows if int(t[6])==j+1)]
save('guide.md',guide)
z=['# 尾声 · 家乡话里的浏览器',nav,*end,'回到故事　'+entry(61),'## 沿着故事找原件']
for t,b in sources_text:z+=['### '+t,b]
save('end.md',z+[link('维基百科《自由和开源软件史》',wiki)])
prior={int(x['新题号'][1:]):x for x in csv.DictReader((root.parent/'research/review/selection.csv').open())}
timepath={}
for f in (root.parent/'timeline/chapters').glob('*.md'):
 for tid in re.findall(r'<a id="(t\d+)">',f.read_text()):timepath[tid.upper()]=f'../timeline/chapters/{f.name}#{tid}'
contents=['| 时期 | 年代 | 题号 | 史料特写 | 跨页 PDF 页序 |','|---|---|---|---|---|']
master=[['题号','篇序','篇名','年','题名','叙事内容','独特命题','主学科','主线','百科主题','百科链接','史料','史料链接','承接前版题号','前版所引年表与研究编号','纸面','PDF页序']]
exports=[['起点','关系','终点','说明']]
for i,g in enumerate(stories):
 q,t,p1,p2,grps=heads[i]
 item=features[i]
 ch=mark(i)+'　'+names[i]
 a=['# '+ch,nav,era(i)+'　｜　'+g[0][0]+'—'+g[-1][0],'**'+q+'**','## '+t,p1,p2]
 if i in (2,4):a+=[cite('jam' if i==2 else 'freedom')]
 contents.append(f'| [{ch}]({file(i)}) | {era(i)} | {g[0][0]}—{g[-1][0]} | [{item[0]}]({file(i)}#feature) | {pages["c"+str(i)]//2+1}—{pages["f"+str(i)]//2+1} |')
 refsheet+=['## '+ch]
 lines=['| 词条 | 百科主题 | 重点史料 | 承接的年表记录 |','|---|---|---|---|']
 for j,v in enumerate(g):
  numstr,yr,name,story,claim,field,thread,old,wp,src,url=v
  n=int(numstr)
  if j%4==0:a+=['## '+grps[j//4]]
  a+=[f'<a id="n{numstr}"></a>',f'### {numstr}　{yr} 年　{name}',story,'> '+claim,link('百科 · '+keyname(v),wp)+'　·　'+link('史料 · '+src,url)]
  oldid=[int(oid)for oid in old.split(',') if int(oid)]
  refs=list(dict.fromkeys(s for k in oldid for s in prior[k]['来源'].split()))
  tids='、'.join(f'[{s}]({timepath[s]})'for s in refs if s in timepath)
  lines.append('| '+' | '.join([entry(n),link(keyname(v),wp),link(src,url),tids or '—'])+' |')
  folio=pages[storylink(n)]+((n-1)%4)//2
  master.append([numstr,i+1,names[i],yr,name,story,claim,fields[int(field)-1],threads[int(thread)-1],keyname(v),wp,src,url,' '.join(f'V{o:03}'for o in oldid),' '.join(refs),folio,folio//2+1])
  exports+=[[wp,'相关百科主题','N'+numstr,name],['N'+numstr,'补充史料',url,src],['N'+numstr,'重点学科',fields[int(field)-1],name],['N'+numstr,'思想线索',threads[int(thread)-1],claim]]
  exports.extend([[f'V{k:03}','前版关联','N'+numstr,prior[k]['新题']]for k in oldid])
  exports.extend([[key,'前版引用年表','N'+numstr,'供比照前版论题，未必覆盖新写的情节']for key in refs if key in timepath])
 t,kind,d,key,tx,cap,tx2,t2,pre,points,claim,refs=item
 a+=['<a id="feature"></a>','## 史料特写　'+t,kind+'　｜　'+d,tx,tx2]
 if key=='distill':
  a+=['原模型 | 蒸馏模型后缀\n---|---\nQwen2.5-Math-1.5B | Qwen-1.5B\nQwen2.5-Math-7B | Qwen-7B\nQwen2.5-14B | Qwen-14B\nQwen2.5-32B | Qwen-32B\nLlama-3.1-8B | Llama-8B\nLlama-3.3-70B-Instruct | Llama-70B',cap]
 elif key=='fork':a+=['2000 年的 OpenOffice.org 到 2010 年分出 LibreOffice。2011 年，原项目交给 Apache。']
 elif key=='pad':a+=['line-numbers 要求 0.0.3，临时补出的版本是 1.0.0。']
 else:
  path=root.parent/f'origins/figures/{key}.svg'
  assert path.exists()
  a+=[f'![{kind}图解](../origins/figures/{key}.svg)',cap]
 a+=['### '+t2,pre]+['**'+sub+'**　'+text for sub,text in points]+['> '+claim,'　·　'.join(cite(k)for k in refs)]
 a+=['[← 上一篇]('+(file(i-1) if i else 'start.md')+')　／　[目录](README.md)　／　[接着读 →]('+(file(i+1) if i<7 else 'end.md')+')']
 save(file(i),a)
 refsheet+=['\n'.join(lines),'**史料特写**　'+'　·　'.join(cite(k)for k in refs)]
save('sources.md',refsheet+['## 补充阅读','\n'.join('- '+cite(k)for k in ['jam','freedom','pythia','latam','cars','cars2'])])
writetable('topics.csv',master)
paths=[
('给程序找一个家',[1,2,3,5,56,74,90],'保存、征集、分发、托管和归档，分别解决后来者寻找旧程序时遇到的不同困难。','比较'),
('把一个能用的东西交出去',[11,12,16,17,31,40],'UNIX 在大学里传播，伯克利的工具、新的网络代码和后来的 FreeBSD 各有不同的分发条件。','项目沿革'),
('钱和自由分开看',[10,15,21,23,30,43,60,95],'为软件付钱、为交付付钱、为长期保障付钱，给收件人留下的权利还须另查许可。','比较'),
('两个计划接到一起',[22,27,32,35,36,38,63,84],'GNU 的工具早于 Linux。内核和工具进入发行版，Ubuntu 和优麒麟又接连从原有工作出发。','协作与技术沿革'),
('一套挑选规则走出 Debian',[48,50,96,110,114,115],'从项目选软件到通用定义，到了人工智能领域又有新的争议。','规则演变'),
('一封建议与一款浏览器',[47,49,51,61,64,75],'网景内部的提议引用了雷蒙的文章。六年间，代码交到新的开发者、译者和用户手中，后来又出现不同的浏览器选择。','历史关联'),
('换一家公司以后',[52,82,87,93],'微软对开源的态度与它在软件市场上的位置都在变，几段材料可以对照着看。','同一机构'),
('旧代码怎样长出两条路',[57,77,80,112,117],'办公软件和数据库遇到的转折不同。旧版本能否继续开发，要看许可、团队和用户愿不愿意同行。','比较'),
('谁替一段公共代码付账',[85,89,94,98,102,107],'发现依赖、保存副本、资助维护、交代软件成分，解决的是不同问题。','比较'),
('让中文用户用得上',[55,66,84,96,97,99,103],'把系统带到用户身边，既要有合用的字库和桌面，还得有人管规则和长期维护。','中国案例对读'),
('谁能教机器说自己的语言',[61,100,105,120],'语言社区从翻译软件到参与机器翻译和模型训练，各地留下了不同的工作记录。','比较'),
('给模型保留一份可查的过去',[108,109,110,111,114,116,119],'能对话、能下载、能察看训练过程、能独立验证，分别需要哪些材料？','比较'),
('改对了，是否还省时间',[113,118],'一场考试衡量模型解题的能力，一次随机试验观察熟练开发者花的时间。','比较')]
para=['# 从一个百科主题读到下一件事',nav,'维基百科的'+link('自由和开源软件史',wiki)+'提供软件共享、自由软件、开源命名、企业参与和协作工具等主题。按问题组织下面的跨篇读法。“比较”只表示可以放在一起读，箭头指推荐阅读次序。各题的百科与史料入口见[索引](sources.md)。']
for t,items,s,label in paths:
 para+=['## '+t,group(items),label+'　'+s]
 for a,b in zip(items,items[1:]):exports.append([f'N{a:03}','延伸阅读 · '+label,f'N{b:03}',t])
save('paths.md',para+['## 卷外阅读　汽车厂之间的约定','维基百科原条目还谈到软件出现前的技术共享。这段历史提供了一个比较。',*automobile,'汽车行业的交叉许可限于约定范围和签约厂商。这里不推断它直接影响了软件运动。',cite('cars')+'　·　'+cite('cars2')])
writetable('relations.csv',exports)
readme=['# 全球开源科技简史 · 从程序共享到人工智能','[从序章开始阅读](start.md)　·　[按历史关系阅读](paths.md)　·　[按学科和命题查阅](guide.md)　·　[查看史料](sources.md)','**开源是在哪一天诞生的？** 1998 年人们给开源取了名字。要弄清一个陌生人怎么能接过别人的程序，改好再交给下一位读者，还要从几十年前机房里的人怎样分享工作读起。','## 八篇一百二十题','本版为连贯的短篇通读稿。每篇含导读、按年代推进的故事和一组史料特写。目录中的页序包括封面，每个跨页占 PDF 一页。','\n'.join(contents),'[从十个学科再读这段历史](guide.md)　·　[尾声　家乡话里的浏览器](end.md)','## 写作与取证','以英文维基百科的'+link('History of free and open-source software',wiki)+'和关联主题选取叙事线索，结合[联合年表](../timeline)、[思想史](../research/ideas)、[实践史](../research/practice)、[前版评审](../research/review)与本次补查的资料独立撰写。百科主题用于导航，原始记录、回忆与研究材料各有适用范围。2022 年后的人工智能议题和各地案例有较多补写。条目选取与命题归纳属于本书的编辑判断。','- [120 题正文与资料表](topics.csv)按新题号、篇名、年代、正文、命题、学科、主线、百科、史料、前版索引和页码整理。每题标一门重点学科和一条主要线索，可有其他解释。\n- [前版逐题对照](review.csv)列出前版每一题的处理理由。85 个旧题在通读本中有直接对应，部分拆开或合并。106 个新编号承接旧题，14 个另立选题。其余 35 个旧题中，31 个保留作研究，4 个作为背景。原有版本仍可查阅。\n- [关系表](relations.csv)把新编号 N、旧编号 V、年表编号 T、主线、学科和来源相连。延伸阅读仅表明可按此顺序阅读。前版的其他研究编号可从[补充资料](../research/review/references.md)和[实践史](../research/practice)核对。','## 生成与校验','在仓库的 narrative 目录执行以下命令。沿用 [sampler](../sampler) 和 [origins](../origins) 的插图、字体和版面。排印使用 Python 3.12、WeasyPrint 70、PyMuPDF 1.26.6、Noto Serif CJK SC、Noto Sans CJK SC 和 Jost，含常规与粗体。','\x60\x60\x60bash\npython make_review.py\npython publish.py\npython compose.py\npython check.py\n\x60\x60\x60','p1.tsv 至 p8.tsv 的列依次为题号、年、题名、叙事、命题、学科序号、主线序号、旧题号、百科链接、史料名、史料链接。text.py 保存篇首、篇末与读者导引。校验覆盖排印内容、图解说明、图文位置、链接写入和书签，不保证外部页面永久可用。通读本供评审，后续可据此扩写。仓库不存放评审 PDF。']
save('README.md',readme)
print(len(master)-1,'题',len(exports)-1,'条关系')
