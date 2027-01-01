# 全球开源实践史与创新组织方式的演化

**一项成果离开原来的团队，还有谁能把它做下去？**

开源给后来者留下另行组织工作的机会。要看这种机会有没有兑现，应追踪第二支团队取得了什么、怎样验证，能否组织一次自己的交付，又为下一批人留下了什么。

[目录](README.md) · [案例](cases.md) · [对读](comparisons.md) · [关系](relations.md) · [来源](sources.md) · [反查](index.md) · [实证](koha.md)

[沿八个时期读简史](comparisons.md#history) · [四个接手动作与两项研究命题](comparisons.md#ideas) · [上一册思想史](../ideas/README.md) · [联合年表](../../timeline/README.md)

## 八条线索与三十二个案例

| 线索 | 案例 | 比较 |
|---|---|---|
| 技术演化史 | [C01　纸带架上的程序库](cases.md#c01)<br>[C02　两间机房各写一半](cases.md#c02)<br>[C03　伯克利把网络程序单独发了出去](cases.md#c03)<br>[C04　一门语言从里约的工程现场出发](cases.md#c04) | [可拆分的技术与可交付的成果](comparisons.md#f1) |
| 协作工具史 | [C05　写出 Git 的人交出了 Git](cases.md#c05)<br>[C06　谁来读这一份修改](cases.md#c06)<br>[C07　撤下一个包，谁有权把它放回去](cases.md#c07)<br>[C08　当任务单可以交给智能体](cases.md#c08) | [当写得更快，等待可能移到哪里](comparisons.md#f2) |
| 社区与组织史 | [C09　各家网站的补丁怎样拼成 Apache](cases.md#c09)<br>[C10　一个发行版怎样选出下一任负责人](cases.md#c10)<br>[C11　图书馆也可以当软件的组织者](cases.md#c11)<br>[C12　从肯尼亚到海地，一条短信的旅程](cases.md#c12) | [组织的开放程度要分岗位观察](comparisons.md#f3) |
| 产权与制度史 | [C13　两条开发线怎样接在一起](cases.md#c13)<br>[C14　万维网留下的两份不同声明](cases.md#c14)<br>[C15　发行版的选包准则走向世界](cases.md#c15)<br>[C16　一份旧代码，两次新的选择](cases.md#c16) | [继承一项成果和决定它的未来](comparisons.md#f4) |
| 产业与商业史 | [C17　机器的账单拆开以后](cases.md#c17)<br>[C18　红帽把一段时间写进合同](cases.md#c18)<br>[C19　从 Debian 到优麒麟，谁定发行日](cases.md#c19)<br>[C20　CentOS 移到了发行之前](cases.md#c20) | [从用户到组织者，中间多了一份责任](comparisons.md#f5) |
| 基金会与治理史 | [C21　独立的浏览器团队靠什么起步](cases.md#c21)<br>[C22　办公套件分出两条路](cases.md#c22)<br>[C23　项目已经捐出，机器还在公司里](cases.md#c23)<br>[C24　捐赠清单以外，还有一张选票](cases.md#c24) | [合并、分叉与逐项交接](comparisons.md#f6) |
| 国家与全球化史 | [C25　政府写过的软件，别的部门怎样找到](cases.md#c25)<br>[C26　换了操作系统，考试也得跟着改](cases.md#c26)<br>[C27　从班加罗尔的程序到埃塞俄比亚的服务](cases.md#c27)<br>[C28　公共资金买下了一段维护时间](cases.md#c28) | [全球传播的最后一段常由当地组织完成](comparisons.md#f7) |
| 跨领域扩散史 | [C29　从一份指令表到一块能启动的芯片](cases.md#c29)<br>[C30　巴西先托管，南非再接手](cases.md#c30)<br>[C31　谁说得出译文究竟好不好](cases.md#c31)<br>[C32　拉丁美洲怎样接着训练一个模型](cases.md#c32) | [同一句开放声明，在不同领域怎样核验](comparisons.md#f8) |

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
