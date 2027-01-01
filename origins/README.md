# 全球开源科技简史 · 开源是怎样诞生的

[从卷首开始阅读](chapter.md)　·　[40 份史料与原件](sources.md)　·　[20 幅独立矢量图](figures)　·　[全书选题表](../research/review/selection.csv)

一个素不相识的人，怎么获得了修改程序、再把成果交给别人的权利？以网景从宣布到实际发布源码的六十八天为首尾，追踪计算机的使用者、大学、企业和自由软件运动怎样改变了软件的生产与传播。

## 怎样读这一册

| 跨页 PDF 页序 | 正文范围 | 与全书的关系 |
|---|---|---|
| 1—2 | 封面、写给读者、目录 | 从今天的浏览器谈起 |
| 3—13 | 第一篇，开源的前史 | 1949—1968 年的八个词条，沿用原定 016—037 面。篇首用网景引出问题 |
| 14—19 | 跨篇通读 A—F | 将第二至第五篇中的相关事件连起来，讲到 1998 年的命名、定义和 Mozilla 代码发布，尾声回看 2004 年的 Firefox |
| 20—21 | 半个世纪的关键节点与十个学科 | 从各自的历史证据出发，讨论三条主线的关联与条件 |
| 22—23 | 原件和出处 | 从正文点数字查原件，索引内可跳回正文 |

全册含封面 45 面，排为封面及 22 个跨页。跨篇通读在本次试读中承担全书导论的作用。它没有占用下一篇的面序，也没有增加第九个时期或改写 120 题总表。

## 与早先规划的衔接

- 采用[独立评审后的八个词条](../research/review/selection.csv)，保留题号、起页、篇幅。每个词条有历史现场和承接下文的问题。第一个故事重写，加入剑桥实验日志、斯科勒的研究和霍珀的口述记录。[六篇试读稿](../sampler/README.md)保留为独立版本。
- [十个学科](../timeline/fields.md)各有不同用处。数学、计算机科学与工业工程出现在当事人的实际工作里。经济学、创新研究及社会学等也帮助今天的读者解释事件。正文区分史实、当事人解释与编者的比较。
- 书稿中区分复制结果、重用程序、准入受限的源码交换和现代开源许可。剑桥与霍珀的关系有口述和论文作证。SHARE 与两家公司有当事人回忆和手册佐证。达特茅斯与 UNIX 在处理等待和协作时可以比较，不能据此推定两者有直接技术传承。
- 配合[全书的三条线索](../research/plan/lenses.md)，把能否动手、能否依法转交、能否长久组织维护分开考察。公开标准、取得源码、自由软件运动、开源命名及其定义各有明确的历史位置。

## 编辑与生成

请在仓库内的 origins 目录运行。沿用 [sampler/art.py](../sampler/art.py) 的封面、卷首用色和图形元素，以及 [research/review](../research/review) 的页序。使用 Python 3.12、WeasyPrint 70.0、PyMuPDF 1.26.6 和 Noto Sans CJK SC、Noto Serif CJK SC、Jost 常规与粗体。需具备 WeasyPrint 系统依赖。

```bash
python -m pip install weasyprint==70.0 pymupdf==1.26.6
python build.py
python publish.py
python check.py
```

- 编辑 [book.txt](book.txt) 中各面的文字、图注、史料号。配套的 [sources.tsv](sources.tsv)、[connections.tsv](connections.tsv)、[fields.txt](fields.txt)、[synthesis.txt](synthesis.txt) 分别记录出处、年表、学科对读与小结。
- [build.py](build.py) 排版，生成本地跨页 PDF。[publish.py](publish.py) 生成网页阅读稿和 SVG 图解。图中文字在 PDF 中仍可检索。
- [check.py](check.py) 校验图文、页序、书签、跳转和来源编号。外部链接随馆藏而变。书稿供内容与版式评审，尚未经出版机构终审。仓库不保存 PDF。
