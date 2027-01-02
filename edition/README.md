# 全球开源科技简史 · 纸书版

王伟　著　｜　1949—2026　｜　2027 年 1 月

以《知识与创新增订版》为底本，八篇 120 题。第一篇至第八篇连读，结语收束全书。篇末回望保留在各篇内。史料按同一组词条编号在书后集中编排。这里的题号以本版为准，与早期通读本、研究规划分别维护。

**2027 年 1 月 2 日单页打样稿**　[史实核查与打样说明](proof/README.md) · [核听记录](revision/listening-log.csv) · 　[精修源文件与取材说明](revision/README.md) · [节目定位表](revision/listen.csv) · [增补来源](revision/sources.csv)

pages 与 art 保存基础排版。构建时优先应用 revision 下的精修内容。edit.py 只改底稿，合成后的逐页文字请看构建生成的 build/proof.md。改动精修段落请直接修改 revision。

[八篇词条目录](catalog.md) · [正文与史料对照](topics.csv) · [资料出处](sources.csv) · [书签层级](bookmarks.json)

| 单页页码 | 内容 |
|---|---|
| 1—23 | 封面、篇目总览、扉页、前言、自序、全书目录、阅读指南 |
| 24—311 | 八篇正文。各篇起于 24、46、76、106、144、182、228、274 页 |
| 312—313 | 全书结语 |
| 314—325 | 八篇对读、联合年表、三条主线对读 |
| 326—371 | 史料选读。按 001—120 顺序 |
| 372—387 | 从原件读历史，八组原件与图解 |
| 388—399 | 人物索引、中英文词条索引。后者并列正文、史料页码 |
| 400 | 封底 |

## 本地构建

本版从文字、版面坐标与图形底稿生成。无须输入任何 PDF。已使用 Python 3.12、PyMuPDF 1.26.6、fontTools 4.61.1、Linux 的 librsvg 2、Cairo 和 GLib 验证。系统字体用 Noto Sans CJK SC、Noto Serif CJK SC 的 Regular 和 Bold、Noto Sans Regular、Noto Serif Italic、Jost Bold、Liberation Sans Bold。字体不随书分发。默认从 /usr/share/fonts 读取，可用 BOOK_FONTS 设置根目录，按本机安装位置调整 build.py 的 fontpaths。简体中文为两套 Noto CJK 合集的第三个字面。

在本目录执行以下命令。

```sh
python3 -m pip install -r requirements.txt
python3 build.py
python3 check.py
python3 proof/check_print.py
```

生成物在 build 目录。打印本为 A4 单页，双面长边翻转，版心略向外移，适合按实际大小打样。无链接注释，保留书签。打印店若另需出血、裁切标记、书脊、指定纸张或 CMYK 配置，应按其设备参数另制。跨页本封面、封底各占一个画面，另有 199 个内文跨页，共 201 个画面。点击词条左页的题号可直达史料所在跨页。

## 文字与版式

- pages 目录每个 TSV 文件收录十页，文件名为起始页。每一页由井号和三位页码标识。其余行依次为水平位置、基线、样式号、字距和文字。坐标从左上角起，以点计。样式见 styles.json，按零起始序号查字体、字号、颜色。字距用百分之一点，单值表示等距，逗号分隔表示逐字推进。改文字时可以清空字距栏，以字体默认宽度排印。
- 单独校字可运行 python3 edit.py 生成 copy 目录的纯文字稿，保留原行序和页码。校完执行 python3 edit.py --apply，再重新构建与校对。按固定行排版，长段改写需要人工调整换行和基线。更换底稿后用 --refresh 重建纯文字稿前请保留未回写的改动。
- art 目录为各页 SVG 图层。每行是三位页码、空格、经过 zlib 压缩和 Base64 编码的 SVG。python3 build.py --unpack 会解出 build/svg 下的 400 幅图。可以用 Inkscape 改图，构建优先读取已解出的图层。运行 python3 pack.py 将改图写回 art 后提交。图上的文字保存在对应 TSV，避免转曲后无法校字。
- links.json 记录电脑跨页本的交互区域。sources.csv 保存资料标签、网址及所在页，包括纸书省略的网页入口。同一原件可能有多个引用位置。若同一资料另有全文或图像，权利以原件为准。
- topics.csv 为检索对照表。改题名或页码时同步核对目录、索引、书签、正文和史料，再运行 python3 catalog.py 更新目录。check.py 检查纸书与跨页本文字一致、图文页数量、目录及全部 120 组正文与史料的对应关系。外部网址的长期可用性与出版授权另行核实。

本目录只维护源文件、索引、参考资料及构建工具。生成的 PDF 不入库。
