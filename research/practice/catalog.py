from pathlib import Path
import csv,json,collections,functools
ROOT=Path(__file__).resolve().parent
repo='https://github.com/X-lab2017/OpenSource-History/blob/main/'
base='research/practice/'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
data=read('data.json')
timeline=read('../../timeline/timeline.json')
ideas=read('../ideas/data.json')
def byid(rows):return {v['id']:v for v in rows}
T=byid(timeline['items'])
D=byid(ideas['references'])
R=byid(data['sources'])
C=byid(data['cases'])
G=byid(data['relations'])
E=data['periods']
F=data['threads']
K=list(csv.DictReader((ROOT/'koha.csv').open(encoding='utf-8-sig')))
def total(k):return sum(int(q[k] or 0) for q in K)
def path(id):
    a=id.lower()
    if id in T:return f"timeline/chapters/{T[id]['era']:02d}.md#{a}"
    if id in D:return f'research/ideas/references.md#{a}'
    if id in C:return f'{base}cases.md#{a}'
    if id in R:return f'{base}sources.md#{a}'
    if id in G:return f'{base}relations.md#{a}'
    if id[0]=='H':return f'research/ideas/hypotheses.md#{a}'
    raise KeyError(id)
def src(id):return repo+path(id)
def dest(id):
    if id in C:return C[id]['page']
    if id in R:return 68+(int(id[1:])-1)//10
    if id in G:
        if G[id]['case']:return dest(G[id]['case'])
        return 45 if int(id[1:])<99 else 39
    raise KeyError(id)
def related(c,ids):return ' · '.join(('●' if a in c['subject_links'] else '○')+a for a in ids)
def links():
    for cid,c in C.items():
        for other in c['timeline']+c['documents']:
            yield {'case':cid,'page':c['page'],'id':other,'relation':('同题' if other in c['subject_links'] else '对读'),'url':src(other)}
tests=[
['再运行','原作者交出的是几段程序和一张说明表。学校接过去，能否在自己的机器上得到相同的结果？','能重建一个已知结果，可以证明资料有用。要判断接手者会不会修改，得再给一项此前未见的需求。','C01 C26'],
['独立修改','一所图书馆要求更改借阅规则。接手者能否自己判断改动影响的范围，并让馆员检验新旧规则？','一次补丁可能完全依靠原团队指导。应把求助次数、审阅时间和返工一同写进记录。','C11 C16'],
['组织交付','能改程序的团队能否使用测试设施、保管名称、安排预算，并向用户发布一个能维护的版本？','把项目交给一家机构，有时早于运行权限转移。应查实际主持过的版本、会议和故障处理。','C23 C24'],
['再次传递','接手者离开以后，第三支团队仅凭留下的资料与工具，能否完成另一项独立改进？','这一步最难证明。南非接手期刊平台有独立运行证据，却仍须另找它帮助下一站的记录。','C30 C31']]
claims=[
['独立的开发路线怎样出现','只要仍有一个可继续使用的版本，原团队的选择就有机会受到另一种方案的检验。要使这个机会成为一条路线，还得找得到能继续工作的人、发布渠道和愿意试用的人。','OpenOffice.org 的两份公告和 Valkey 的首版能证明另有团队承接。两组材料都不能给出全部失败尝试的数量。只考察存活者，很容易夸大分叉成功的机会。','以每次改变分发条件或停止维护的公告为起点，纳入所有受影响项目，包含无人接手者。比较一年内独立发行、两年内仍修复问题的比例，记录原有规模、行业和企业支持。','若所谓分支长期只是同步副本，或每次发布仍须原团队控制账户，判断应退回到“代码可取得”。','H01 H02 C16 C20 C22'],
['知识怎样成为更多人的创新能力','把资料留在网上，最先增加的是可查到的知识。接手者能验证它、改变它和教别人接手，社会才多了一批能继续解决问题的人。这几件事有时相隔数年。','喀拉拉的手册和实操考试，南非的培训与本地安装，为观察接手过程提供了中间证据。两例都没有把当地原有能力、额外预算和制度支持的影响剥离。','让条件相近的团队取得相同程序，分批补充整理过的说明、样例与带教。第一次重复已知结果，第二次完成新任务，第三次把资料交给未参与的团队。记录全部投入和失败。','若只缩短了第一次安装，或节约的时间都转成原作者加班，就应缩小结论的范围。','H03 H04 C26 C27 C30']]
def validate():
    assert len(C)==32 and len(R)==102 and len(G)==100
    assert len({x['url'] for x in R.values()})==len(R)
    assert len(F)==len(E)==8
    for c in C.values():
        assert set(c['timeline'])<=set(T) and set(c['documents'])<=set(D)
        assert set(c['subject_links'])<=set(c['timeline']+c['documents'])
        assert all(R[x]['case']==c['id'] for x in c['sources'])
        assert len(c['edges'])==3
        for key in c['edges']:
            assert G[key]['case']==c['id'] and set(G[key]['sources'])<=set(c['sources'])
    for e in G.values():
        assert e['sources'] and set(e['sources'])<=set(R)
    for k in E:
        assert all(T[x]['era']==k['num'] for x in k['timeline'])
    assert [total(k) for k in ('patch','test','both','test_only','union','next_list','next_patch','multi_test_only','multi_union')]==[642,807,368,439,1081,131,27,410,1044]
    for r in K:
        assert int(r['union'])==int(r['patch'])+int(r['test'])-int(r['both'])
    return True
if __name__=='__main__':
    assert validate()
    print(f'{len(C)} cases, {len(G)} directed records, {len(R)} references, {len(list(links()))} crosswalk entries, {len(K)} releases. OK.')
