# 编校与本地生成

[全库目录](../../README.md) · [研究目录](README.md)

## 本版依据

《全球开源思想史与经典文献谱系》1.0 与联合年表选题研究版 1.0 共用 T001–T180。年表数据在 [timeline.json](../../timeline/timeline.json)，研究正文和题录在 [data.json](data.json)。研究使用两份独立的原始数据文件，保留原年表旧页码。Markdown、关联表与评审稿据此生成。

| 记录 | 含义 |
|---|---|
| E01–E08 | 八个时期的历史叙述 |
| S01–S30 | 专题、判断、延伸问题、文献与参读 |
| D001–D150 | 作品或事件文件。每条含作者、年份、题名、版本、材料类型、在线依据、选读说明与 T 号 |
| Q01–Q12 | 争论双方的主张与可检验的分歧 |
| H01–H04 | 两个研究命题和各自的检验设计 |
| P01–P50 | 人物索引，号码指向相关材料 |
| L01–L18 | 文献引用、条文承接、批评或版本关系，按六组排列 |

同一文献或事件记录，指作品本身就在年表中，或材料直接记载某项发布和决定。若两者只是在说明同一个问题，标为主题对读。文献之间的关系另列在 [lineage.md](lineage.md)，附核对位置。材料分类与访问深度分别标注。文本或选段包括当事人自述与机构网页，题录或摘要只支持书目信息和公开梗概。

## 从仓库根目录运行

Python 3.12 下核验。重建网页、Markdown 和 CSV 只需标准库。命令会重写对应的生成文件，先在 JSON 中完成修订。

```bash
python timeline/render.py
python research/ideas/catalog.py
python research/ideas/markdown.py
python check.py
```

打开本地的 `timeline/build/timeline.html` 可离线筛选年表。年表总目和本页是手写文件，增订时另行更新。

## 输出评审 PDF

安装系统字体 Noto Sans CJK、Noto Serif CJK（常规及粗体的 TTC 文件）和 DejaVu Sans。默认使用 Debian 的 `fonts-noto-cjk` 和 `fonts-dejavu`。也可将环境变量 `NOTO_PATH`、`DEJAVU_PATH` 指向字体文件所在目录。子集字体仅在本地生成。

```bash
python -m pip install -r research/ideas/requirements.txt
python research/ideas/make.py
```

输出在 `research/ideas/build/`。本版排版按 110 页设计，书签与反查依赖对应页码。增删版块时应一并更新页码映射、目录、正文中的固定页码与版本校验。只修订文字时，留意缺字及行宽警告。

## 如何修订

请在勘误中列出编号、要核实的句子、证据位置与所据版本。原文、后来的回忆和编者的解释应分别说明。保留已发布的编号，不把新条目插入旧编号序列。年表新记录从 T181 起编。新增条目时需更新总目、统计及版式。
