"""Render portable reading copies and tables from the reviewed data."""
from catalog import *
def save(fn,s):
    (ROOT/fn).write_text(s.strip()+'\n',encoding='utf-8')
def table(fn,rows):
    with (ROOT/fn).open('w',encoding='utf-8-sig',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def one(s):
    u=path(s)
    return f'[{s}]('+(u[len(base):] if u.startswith(base) else '../../'+u)+')'
def refs(ids,cid=None):
    return ' · '.join(('●' if s in C[cid]['subject_links'] else '○')+one(s) if cid else one(s) for s in ids)
def anchor(s):return f'<a id="{s.lower()}"></a>\n\n'
nav='[目录](README.md) · [案例](cases.md) · [对读](comparisons.md) · [关系](relations.md) · [来源](sources.md) · [反查](index.md) · [实证](koha.md)\n\n'
def relation(r):
    return f"| {one(r['id'])} | {r['year']} | {r['subject']} | {r['action']} | {r['object']} | {refs(r['sources'])} |\n"
def render():
    assert validate()
    intro='# '+data['title']+'\n\n**'+data['intro']+'**\n\n开源给后来者留下另行组织工作的机会。要看这种机会有没有兑现，应追踪第二支团队取得了什么、怎样验证，能否组织一次自己的交付，又为下一批人留下了什么。\n\n'
    intro+=nav+'[沿八个时期读简史](comparisons.md#history) · [四个接手动作与两项研究命题](comparisons.md#ideas) · [上一册思想史](../ideas/README.md) · [联合年表](../../timeline/README.md)\n\n'
    intro+='## 八条线索与三十二个案例\n\n| 线索 | 案例 | 比较 |\n|---|---|---|\n'
    cases='# 三十二个案例\n\n'+nav+'每个案例选三条可核对的关系。● 为同题事件或文献，○ 为对读。两种链接均不自动表示因果。年份可指事件、报告、财年或公告，见说明。\n\n'
    comp='# 通史与八组比较\n\n'+nav+anchor('history')+'## 八段历史\n\n'
    for e,era in zip(E,timeline['eras']):
        comp+=f"### {era['start']}—{era['end']}　{e['heading']}\n\n{e['story']}\n\n{refs(e['timeline']+e['cases'])}\n\n"
    for f in F:
        i=f['num']
        rr=[v for v in C.values() if v['thread']==i]
        intro+="| "+f['name']+" | "+'<br>'.join(f"[{z['id']}　{z['title']}](cases.md#{z['id'].lower()})" for z in rr)+" | ["+f['compare']+f"](comparisons.md#f{i}) |\n"
        comp+=anchor('f'+str(i))+'## '+f['name']+'　'+f['compare']+'\n\n'+f['intro']+'\n\n'+'\n\n'.join(f['essay'])+'\n\n**继续查证**　'+f['check']+'\n\n'
        supp={2:['R025'],3:['R027'],5:['R096','R097','R098','T126'],6:['G097','G098','R095','T096'],7:['R102'],8:['R099','R100','R101']}.get(i,[])
        comp+=refs(f['compare_cases']+f['documents']+supp)+'\n\n'
        cases+='## '+str(i)+'　'+f['name']+'\n\n'+f['intro']+'\n\n'
        for z in rr:
            k=z['id'];cases+=anchor(k)+f"### {k}　{z['title']}\n\n{z['dates']}　·　{z['place']}　·　评审稿第 {z['page']} 页\n\n**{z['question']}**\n\n"+'\n\n'.join(z['paragraphs'])+'\n\n'
            cases+='| 编号 | 年 | 起点 | 动作 | 对象 | 核验 |\n|---|---|---|---|---|---|\n'+''.join(relation(G[x]) for x in z['edges'])+'\n'
            cases+='**史料边界**　'+z['limit']+'\n\n来源　'+refs(z['sources'])+'\n\n年表　'+refs(z['timeline'],k)+'\n\n文献　'+refs(z['documents'],k)+'\n\n'
    comp+=anchor('ideas')+'## 接手一项工作有多难\n\n'
    for h,q,a,idx in tests:comp+='### '+h+'\n\n'+q+'\n\n'+a+'\n\n'+refs(idx.split())+'\n\n'
    for h,lead,obs,test,limit,idx in claims:comp+='### '+h+'\n\n'+lead+'\n\n'+obs+'\n\n**拟议检验**　'+test+'\n\n**收窄判断的情形**　'+limit+'\n\n'+refs(idx.split())+'\n\n'
    comp+='## 取样范围\n\n八条线索各选四例。以可核对材料为先，公开档案较多、持续运作的项目更容易入选。案例数不代表各地区真实份额。对失败率的估计还要从旧项目停维清单回访未接手者。人名、事件与制度的时间先后本身不构成影响关系。\n\nFreeBSD 2.0 的同期公告在 1994 年 11 月，手册回忆称 12 月发行。两种口径见 '+refs(['R008','R009'])+'。喀拉拉与欧拉的日期差异见 '+refs(['C26','C24'])+'。'
    intro+="""
## 数据与复核

研究评审稿 1.0，取材至 2026 年底。C 标识案例，G 标识动作，R 标识本册来源。T 与 D 沿用联合年表和思想史原编号。只选有材料可核对的典型转折，不能按案例数推断全球分布或成功率。

- [结构化底稿](data.json) 与 [100 条关系 CSV](relations.csv)。同一事件可有多方，分行记录，图中箭头只表示指定的动作。
- [185 条跨册对应](crosswalk.csv) 区分同题和比较阅读。PDF 页码对应本册评审稿。
- [Koha 逐年数据](koha.csv) 与 [复算程序](koha.py)。只发布汇总，不发布个人名单。
- [102 项资料索引](sources.md) 保留原件、项目回顾、论文或题录的查找位置。第三方内容按各自条款使用。

## 从仓库根目录构建

Python 3.11，安装 Noto Sans CJK、Noto Serif CJK 和 DejaVu 字体。默认路径见 typeface.py，可用 NOTO_PATH 与 DEJAVU_PATH 指定字体目录。以下命令在独立 Python 环境运行。成果写入忽略的 build 目录。

~~~bash
cd research/practice
python -m pip install -r requirements.txt
python catalog.py
python render.py
python atlas.py
python make.py
cd ../..
python check.py
~~~

另行运行 python research/practice/koha.py 可联网下载固定版本，或传入存有 18.md 至 26.md 的目录。程序校验文件标识后才生成表格。更改底稿后请复核分析、图注、页码和出版文字中的数字。
"""
    rel='# 一百条演化关系\n\n'+nav+'每案三条。末四条分别记录合并与企业项目孵化。同一年可能有多件事，同一件事可能有多个参与者。类型只描述本行动，不能相加得出独立事件总数。\n\n'
    for k,r in G.items():
        rel+=anchor(k)+f"### {k}　{r['year']}　{r['subject']} → {r['action']} → {r['object']}\n\n{r['kind']}　·　"+(one(r['case']) if r['case'] else '[专题比较](comparisons.md#f'+str(r['thread'])+')')+'　·　'+refs(r['sources'])+'\n\n'+r['note']+'\n\n'
    sou='# 本册资料索引\n\n'+nav+'题名链接至原件、档案、论文或可核验题录。另见 [Koha 九份固定版本原件](koha.md)。\n\n'
    for k,r in R.items():
        sou+=anchor(k)+f"### {k}　[{r['title']}]({r['url']})\n\n{r['locator']}　·　"+(one(r['case']) if r['case'] else '[比较研究](comparisons.md)')+'\n\n'
    idx='# 从年表与文献反查案例\n\n'+nav+'● 同一主题　○ 比较阅读。列出本册案例页中的链接，其他篇章仍保留在原册。\n\n'
    for name,items in [('联合年表',T),('思想史与经典文献',D)]:
        idx+='## '+name+'\n\n| 原编号 | 主题 | 案例 |\n|---|---|---|\n'
        for key,z in items.items():
            vals=[('●' if key in c['subject_links'] else '○')+one(s) for s,c in C.items() if key in c['timeline']+c['documents']]
            if vals:idx+=f"| {one(key)} | {z['title']} | "+' · '.join(vals)+' |\n'
    ko='# 实证小史　只数补丁会漏掉谁\n\n'+nav+"""选取 2018—2026 年连续九个 .05.00 主版。按英文发布说明的两组个人致谢，去掉行尾次数，统一 NFC、大小写和连续空白，保留重音、次序和别名。在每一版内对补丁与测试名单各自去重，再求交集和并集。

**九版合计 1,081 条署名与版本的组合，其中 439 条只列在测试栏，占 40.6%。** 只看补丁会漏掉这些署名。一个署名可以在不同版本出现。名单不证明独立人数、职业、工时或志愿身份。

| 固定版本 | 补丁 | 测试 | 两者 | 仅补丁 | 仅测试 | 并集 | 次年再见 | 次年补丁 |
|---|---|---|---|---|---|---|---|---|
"""
    for r in K:
        ko+=f"| [{r['version']}]({r['url']}) | "+' | '.join(r[j] or '—' for j in 'patch test both patch_only test_only union next_list next_patch'.split())+' |\n'
    ko+="""
以每一行仅测试署名为起点，匹配次年同系列版的两栏。前八版 371 条记录中，131 条在次年两栏之一再见，27 条在补丁栏。它们可能早就写过补丁。只有单一时间切片，无法估计转岗或流失率。

如果要求名字中至少有一个空格，只列在测试栏的比例变成 410 / 1,044，约 39.3%。这项敏感性检查不能消除同名、异名或记载不全。另有 184 行新功能资助致谢，早期与后期措辞不同，行数不代表独立机构数。

[原始汇总表](koha.csv) · [复算程序](koha.py) · [返回案例](cases.md#c11)
"""
    for n,v in [('README',intro),('comparisons',comp),('relations',rel),('sources',sou),('index',idx),('cases',cases),('koha',ko)]:save(n+'.md',v)
    table('relations.csv',[{**r,'sources':' '.join(r['sources'])} for r in G.values()])
    table('crosswalk.csv',list(links()))
if __name__=='__main__':render()
