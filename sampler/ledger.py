"""图表数据与文献。页号以印刷页计。"""
import csv
from pathlib import Path
repo='https://github.com/X-lab2017/OpenSource-History/tree/4df185abc89093f7a472b22d3f288c140d8cebf3/research/review'
kh='https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_'
guide='https://www-users.york.ac.uk/~mjf5/stuff/Docs/EdsacTG.pdf'
sells='https://purehost.bath.ac.uk/ws/portalfiles/portal/187930951/UnivBath_PhD_2009_E_A_Sells.pdf'
eht='https://openaccess.inaf.it/bitstream/20.500.12386/29344/1/The_Event_Horizon_Telescope_Collaboration_2019_ApJL_875_L4.pdf'
paper='https://arxiv.org/pdf/2501.12948v1'
sources=[
(1,'剑桥大学 · EDSAC 史料','1949 年 5 月 6 日的平方数程序。','https://www.cl.cam.ac.uk/~mr10/Edsac.html'),
(1,'M. Campbell-Kelly · Edsac Tutorial Guide','第 22—26 页，图 9—11。立方数是教程示例，P6 是库中实有的子程序。',guide+'#page=22'),
(1,'剑桥大学 · Relics Project','藏品 CL-126/99，纸带及纸盒标签。彩色与白色在本书中用来区分两份程序。','https://www.cl.cam.ac.uk/relics/database/?machine=EDSAC+I'),
(37,'Ross Ihaka · R 语言早期史，1998','1993 年试用、1995 年公开源码、1996 年邮件列表和 1997 年扩大核心组。','https://cloud.r-project.org/doc/html/interface98-paper/paper_2.html'),
(53,'Ransom、Cormack、Blake · Koha 与 Horowhenua','2009 年三位当事人回忆馆员参与、电话线与开馆情形。','https://journal.code4lib.org/articles/1638'),
(53,'Koha · 项目年表','2000 年 1 月投入使用。上线和新年开馆的日期分开看。','https://koha-community.org/about/history/'),
(53,'Koha · 第 38356 号修改','提交说明和八步测试单。图中展示预期结果。','https://github.com/Koha-Community/Koha/commit/abf74c4a26f0d257d56082bf4d190cd4d405b40c'),
(53,'Koha · 25.05.00 发布说明','第 38356 项、两栏致谢。原版固定到项目提交。',kh+'25_05_00.md?plain=1#L172'),
(53,'X-lab · 九次发布的复算记录','2018—2026 年各取 .05.00 版。按署名合并，计数单位随问题而变。',repo),
(73,'RepRap Ltd · RepRap’s Birthday，2016','项目方追记螺丝刀和皮带的故事。','https://reprapltd.com/repraps-birthday/'),
(73,'Jones 等 · Robotica 29，2011','第 187—188 页。张紧器装回子机，打印约 20 分钟。粘接是作者的设想。','https://adrianbowyer.com/Publications/robotica-reprap-paper.pdf#page=12'),
(73,'E. A. Sells · 巴斯大学博士论文，2009','第 136—138 页，图 76—79。单喷头 Darwin 清单和两种分母。',sells+'#page=155'),
(94,'EHT 合作组 · M87 第四篇，2019','第 5—6 节，图 4、5。四组首轮成像和三套流程的模拟检验。',eht+'#page=9'),
(94,'EHT · 观测数据与发布日历','2019 年 4 月 10 日的数据与 4 月 24 日的成像流程。','https://eventhorizontelescope.org/for-astronomers/data'),
(94,'EHT · 2019-D01-02 软件库','三套流程，含数据处理与软件版本差异说明。','https://github.com/eventhorizontelescope/2019-D01-02'),
(94,'EHT · 关于外部重分析的回应，2022','合作组对异议的答复，代表其中一方的解释。','https://eventhorizontelescope.org/blog/imaging-reanalyses-eht-data'),
(118,'DeepSeek-AI · DeepSeek-R1 首版技术报告','2025 年 1 月，§2.3.3、§2.4、§4.1 与表 6。按首版核对样本、模型及测试成绩。',paper+'#page=10'),
(118,'DeepSeek-AI · 模型清单与许可说明','六个蒸馏模型的底座与来源。具体使用条件须核对对应版本。','https://github.com/deepseek-ai/DeepSeek-R1#3-model-downloads'),
(118,'DeepSeek · 发布公告','2025 年 1 月 20 日，R1 与六个蒸馏模型。','https://deepseek.com/en/news/deepseek-r1/')]
models=[('Qwen2.5-Math-1.5B','Qwen-1.5B'),('Qwen2.5-Math-7B','Qwen-7B'),('Qwen2.5-14B','Qwen-14B'),('Qwen2.5-32B','Qwen-32B'),('Llama-3.1-8B','Llama-8B'),('Llama-3.3-70B-Instruct','Llama-70B')]
scores=[('AIME 2024',47.0,72.6),('MATH-500',91.6,94.3),('GPQA Diamond',55.0,62.1),('LiveCodeBench',40.2,57.2)]
parts=[('打印件',112),('杆件',39),('电子组件',12),('模制件',7),('其他',63),('紧固件',618)]
assert sum(x[1] for x in parts)==851
def counts():
 table=list(csv.DictReader(open('koha.csv')))
 def record(cut):return next(q for q in table if q['min_versions']==str(cut))
 assert [(r['total'],r['test']) for r in table]==[(a['signatures'],a['test_alone']) for a in csv.DictReader(open('../research/review/koha-repeat.csv')) if a['filter']=='all']
 frame=record(2)
 jobs=[int(frame[t]) for t in ['test','both','patch']]
 a=[z for z in csv.DictReader(open('../research/review/koha-transitions.csv')) if z['filter']=='all' and z['role']=='test']
 flows=[sum(int(z[t]) for z in a) for t in ['test_only_next','both_next','patch_only_next','not_seen_next']]
 assert sum(jobs)==210 and sum(flows)==371 and sum(flows[:-1])==131
 return jobs,flows
sources.append((94,'Miyoshi 等 · 独立重建，2022','用公开观测资料重新成像，提出视场选择的异议。与第 16 条对读。','https://arxiv.org/abs/2205.04623'))
