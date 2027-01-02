from render import *
begin();cover()
for i,v in enumerate(S):opener(i,v);article(i,v)
refs=json.load(open('references.json'))
page(K,'从播客里找开源')
head('篇末回望　／　一次检索实验','2026    /    51',M)
txt(34,120,'只搜标题，',38,'t',W)
txt(34,175,'漏掉了十九期。',38,'t',Y)
para(36,224,'翻开《后互联网时代的乱弹》2026 年的目录，连同特别篇，一共有五十一期。想找谈开源的节目，你会查哪一栏？',426,13.9,22,'r',B)
cat=list(csv.reader(open('catalogue.csv')))[1:]
assert len(cat)==51 and sum(int(v[2])for v in cat)==1 and sum(int(v[3])for v in cat)==20
for j,(no,name,a0,b0) in enumerate(cat):
 x=36+j%9*48;y=302+j//9*40
 rect(x,y,43,34,Y if int(a0)else M if int(b0)else '254156')
 mid(x+21.5,y+23,no,13,'m',K if int(b0)else W)
 if int(a0):line(x+10,y+27,x+33,y+27,K,2)
 elif int(b0):disc(x+37,y+6,2,K)
 link(x,y,43,34,'https://www.x-lab.info/Tech-Human-Future/listen.html?ep='+no+'&t=0')
for j,(t,l,c)in enumerate([('两栏都有','01',Y),('只在章节里','19',M),('两栏都没有','31',B)]):
 x=36+144*j;txt(x,578,l,24,'n',c);txt(x+31,576,t,11.4,'b',c)
para(36,615,'每格为一期，格内是节目编号。按播出日期排列。只查连续出现的“开源”两字，章节里出现多次也只计一期。',424,11.6,18,'s',W)
foot(W)
page(B)
head('把耳朵也用上','LISTENING NOTES')
txt(36,109,'还有一格，藏在深蓝里',25,'t')
para(36,155,'只读题名，能找到第 201 期《AI时代的开源》。加查每一节的小标题，又多了十九期。现在，可以放心地把剩下的三十一格都划掉吗？',422,13.5,22)
for j,(ep,tit,tm,t)in enumerate([('231','Anthropic 求监管','01:18:28','题名里找不到“开源”，目录却有一节叫“开源捐助”。章节标在 1 小时 15 分 12 秒。再往后听三分多钟，可以听到一个难题。人人都在用的工具，得到的捐助也一定多吗？'),('198','研发都是冒险历程','01:38:15','题名和章节名都没有“开源”。听到这里，话题转向华为捐赠、开放原子开源基金会和开源鸿蒙的启动。只查两栏，连这一段也会漏过去。')]):
 y=264+j*158;line(36,y-26,464,y-26,K);txt(36,y,ep,22,'n',colors[0]);txt(83,y,tit,14,'b');rt(464,y,tm,13,'m',colors[0]);para(36,y+32,t,423,12.9,21)
 link(36,y-20,428,122,refs[8][j+1])
rect(36,552,5,72,colors[0]);para(56,577,'查到多少，先要说清查过什么。\n'.strip(),400,16,22,'t',colors[0]);para(56,607,'下一班同学来编这份目录，你想请他们多留哪一栏？',401,12.7,19)
foot()
page(B,'史料与图版')
head('书后　／　史料选读','SOURCES')
txt(36,101,'从哪一页查起',24,'t')
labels=[['剑桥大学数学实验室试机日志，1949 年 5 月 9—10 日。','R. S. Scorer 的函数表论文，1950 年，第 107—112 页。'],['家酿计算机俱乐部通讯创刊号，1975 年 3 月。核到会人数与争论。'],['斯托曼文集第三版所收 GNU 最初公告，1983 年 9 月 27 日。','斯托曼回忆 GNU 计划，参看动工时间。'],['Linux 0.01 发布说明，查键盘限制。','Linux 0.11，keyboard.S，核对换挡表和文件开头的致谢。'],['科斯特的泰晤士河记录，2004 年 9 月 13 日。','开放街图邮件列表，2004 年 12 月 11 日，首条街道。'],['文泉驿点阵统计第 001 号，查 2005 年 4 月 10 日进度。','文泉驿早期制字计划。'],['京都山樱花期历史记录及 2026 年 11 月订正说明。','英国气象局，2022 年京都花期研究介绍。'],['洛桑联邦理工学院发布公告，2025 年 9 月 2 日。','Apertus 技术报告，表 24。核对两个翻译方向的分数。'],['《后互联网时代的乱弹》2026 年节目目录。第 198、231 期见前页。']]
for j,ls in enumerate(labels):
 y=143+j*56;line(36,y-15,464,y-15,gray);txt(36,y+7,S[j][0] if j<8 else '附',14,'b',colors[j%8])
 for r,t in enumerate(ls):
  txt(93,y+2+18*r,t,10.8,'s',K,368);link(90,y-11+r*18,372,16,refs[j][r])
txt(36,657,'词号沿用全书。电子样书可点资料名称查看来源。',10.5,'s',G);foot()
page(W)
head('书后　／　图版来源','IMAGE CREDITS')
txt(36,97,'九件图版与一套点阵',24,'t')
for j,v in enumerate(imgs.values()):
 y=141+j*47;line(36,y-16,464,y-16,gray);txt(36,y+3,v['page'],16,'n',colors[0]);txt(77,y,v['subject'],11.2,'b',K,380)
 txt(77,y+17,v['credit'],9.7,'s',G,270);rt(464,y+17,v['license'],10,'m',G)
 link(36,y-14,310,35,v['record'])
 if v['terms'].startswith('https'):link(353,y,114,22,v['terms'])
para(36,576,'图版均取自 Wikimedia Commons，按源文件整幅置入。第 11、16 页使用库内已有的裁切版本。PD 表示公有领域。点页码可查文件页，点许可简称可查条款。',426,10.4,16,'s',G)
txt(36,639,'许可条款　creativecommons.org/licenses/　按 by 或 by-sa 加版本号查阅。',9.6,'s',G,426)
txt(36,656,'点阵、键盘与封面纸带按原理绘制，均为示意。',9.8,'s',G);foot()
page(K,'封底')
ribbon(250,293)
rect(0,0,500,89,K);rect(0,499,500,201,K)
txt(35,50,'全球开源科技简史',15,'b',W)
rt(465,50,'1949 — 2026',16,'n',M)
txt(35,552,'一张数表留下答案，',25,'t',W)
txt(35,591,'一段程序还能帮后来的人解新题。',25,'t',W,430)
line(36,627,464,627,M)
txt(36,659,'王 伟　／　视觉样书',11,'b',M);rt(464,659,'X–LAB     2027.01',10,'m',M)
import render;assert len(render.d)==40
output('book')
