# 全球开源科技简史 · 视觉样书与全书设计方案

2027 年 1 月第一轮设计评审。基于 8651c59 的 400 页校样，独立试排 40 页。保留原书目录与页码，样书页码独立。PDF 仅用于评审，不入库。

- [全书图解设计表](matrix.csv) 按原书页码、史料页和图类列出 120 条设计指令。8 条已试排，112 条为提案。编辑指令请改 [artbrief.txt](artbrief.txt)，每行对应一个词条。
- [样书正文](stories.txt) 和 [引证](references.json) 配合 render.py 中的图解使用。教学示意不充当历史原件。
- [节目目录](catalogue.csv) 取自上版 revision/catalogue.csv。第 36–37 页展示标题与章节检索的差异，不能据此认定已回听全部音频。
- [对标样张](benchmarks.json) 指向出版社页面。方案末页另列对标著作。没有收录对标书的原图。

## 重建与检查

在本目录中用 Python 3 和 requirements.txt 安装依赖。BOOK_FONTS 默认为 /usr/share/fonts，需在其下提供以下字体，中文使用 TTC 的第 2 号字面（从 0 起计）。字体变化后清空 build 中的字体缓存再生成。

- opentype/noto/Noto{Sans,Serif}CJK-{Regular,Bold}.ttc
- truetype/artifacts/barlow-condensed/BarlowCondensed_700Bold.ttf
- truetype/artifacts/dm-mono/DMMono_400Regular.ttf

```sh
python -m pip install -r requirements.txt
python grid.py
python book.py
python plan.py
python check.py
```

build 下 bookspread 为 21 屏跨页，book 为 40 页单页，plan 为 22 页方案。检查包含图像哈希、页数、文字一致性及内部链接范围。安装 Poppler 时另作解析检查。单页按实际大小居中试印。纸张、书脊、出血和印厂色彩配置须在付印前确定。

## 图像署名与使用

assets 保留原图，各自适用下列条款。请连同[逐图档案](images.csv)保留作者、来源和授权链接。出版前逐项复核使用范围、人物权利和改编要求。

- [EDSAC I，剑桥，1948 年 6 月](https://commons.wikimedia.org/wiki/File:EDSAC_%2819%29.jpg) · Computer Laboratory, University of Cambridge · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)
- [W. Renwick 与五孔纸带阅读器，1948 年](https://commons.wikimedia.org/wiki/File:EDSAC_%2820%29.jpg) · Computer Laboratory, University of Cambridge · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)
- [Altair 8800 与 33 型电传打字机](https://commons.wikimedia.org/wiki/File:Altair_8800_and_Model_33_ASR_Teletype.jpg) · Tim Colegrove · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [计算机历史博物馆藏 Altair 8800，2009 年](https://commons.wikimedia.org/wiki/File:Altair_8800_at_the_Computer_History_Museum%2C_cropped.jpg) · Todd Dailey · [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)
- [理查德·斯托曼，法国圣艾蒂安，2008 年](https://commons.wikimedia.org/wiki/File:NicoBZH_-_Richard_Stallman_%28by-sa%29_%2810%29.jpg) · NicoBZH · [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)
- [林纳斯·托瓦兹，德国杜塞尔多夫，2014 年](https://commons.wikimedia.org/wiki/File:LinuxCon_Europe_Linus_Torvalds_03_%28cropped%29.jpg) · Krd / Von Sprat · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
- [开放街图实地调查，菲律宾瓜瓜镇，2013 年](https://commons.wikimedia.org/wiki/File:Guagua_ESSC-OSMPH_Training_field_survey.jpg) · Eugene Alvin Villar (seav) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [歌川广重《富士三十六景》中的江户赏樱图](https://commons.wikimedia.org/wiki/File:Cherry-Blossom-Utagawa-Hiroshige-36-Views-of-Mount_Fuji-Series-7.jpg) · Utagawa Hiroshige · [PD](公版作品)
- [瑞士格劳宾登州，特鲁普春山谷，2007 年](https://commons.wikimedia.org/wiki/File:Val_Trupchun.jpg) · Earth explorer · [PD](作者释入公有领域)
