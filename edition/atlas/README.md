# 全球开源科技简史 · 图文复审版

**印厂打样稿**　[320 页书芯与独立封面](Proof.md) · [120 条图版清单](register.csv) · [正文与跨页定位](locator.csv)。下列含封面在内的 320 页版为前版。

**新版**　[320 页精简本与重建说明](Compact.md) · [120 个词条新页码](pages320.csv) · [图版新页码](plates320.csv)。以下为 400 页图文复审版留档。

王伟 著　｜　第一部　知识与创新　｜　1949—2026

以 e5be543a 中的 [400 页终审校样](../README.md) 和 [视觉样书](../visual/README.md) 为底本。保留纸书页码。纸带贯穿封面与封底，八个历史时期用各自的颜色、图案和页边标记。下图仅演示 22 毫米书脊。

![联封样张](jacket.png)

## 看图与修订

- [复审说明及纸样路径](review.md) 和 [400 页审读记录](review.csv)。保留全部页码，署名随图阅读。[120 个词条](guide.csv) 按正文、跨页屏号、史料、图题、事实依据对应。
- [50 件图版档案](plates.csv) 包含 35 件新增图像和 15 件沿用图像。逐件记录作者、条款、原件网址、像素及哈希。点击跨页版图片可进入相关记录。第 183 页的方格依据[文泉驿统计](https://wenq.org/legacy/index.cgi?action=browse&id=Stat1&revision=1)。
- 第 238 页的 [8 个样本](fashion.json) 取自 Fashion-MNIST 测试集，见 [MIT 许可](fashion-LICENSE)。保留 28 × 28 灰度格，不计入历史图版分辨率。可用 samples.py 加本地测试集压缩文件重建。
- [20 段音量数据](levels.json) 对应[核听记录](../revision/listening-log.csv)。用 evidence.py 加本地音频目录重算。逐文件验哈希，按建议起听时刻解码，64 格分别求均方根。第 282 页小图抽取其中 24 点。未再上传音频。
- [左页图稿参数](lens.txt) 按词号排列。图版从 plates.csv 按页读取。其余见 drawings.py。右页颜色分配见 paper.py。第 305 页依据[论文表 24](https://arxiv.org/pdf/2509.14233)。编辑文字请同步检查[校样精修层](../revision/README.md)和[正文目录](../topics.csv)。

## 重建

请在本目录运行。沿用 [原书依赖](../README.md) 和 [样书字体](../visual/README.md)，另需 Poppler 的 pdftotext、pdftoppm。准备步骤调用上级 build.py 的排版初始化和文字处理部分，对上级结构有依赖，建议按同一提交检出。换字体后请清除字体缓存。

```sh
python -m pip install -r ../visual/requirements.txt
python prepare.py
python press.py
python assemble.py
python catalogue.py
python verify.py
python audit.py
python jacket.py 22
pdftoppm -singlefile -scale-to 1350 -png build/jacket.pdf jacket
```

- audit.py 可加上一版 build/trim.pdf 的备份路径以重做缩图比对。无参数时该列留空。
- build/print.pdf 供 A4 纵向实际大小、长边翻转、双面试印。每个书页约 176 × 247 毫米。内侧多留装订空间。400 页包含封面与封底。若另做封面，内文页序及空白页由印厂另行确认。
- build/spread.pdf 为 201 屏。封面、封底各一屏，内页按偶数页在左排列。第 2 页、各篇目录、词条号、史料与索引均可跳转。
- build/jacket.pdf 使用命令末尾指定的书脊毫米数。22 只是试排值。实印纸厚、折手、书脊、出血、色彩和图片使用范围应在印前复核。当前文件为桌面打样，不含印厂拼版。
- [本次检查](verification.txt) 记录两版文字、字体、栅格化、索引、书签、时间码和链接。网址检查限于 PDF 链接保留及目标匹配。验证值针对本次交付，重建可能因文件标识与字体变化产生新哈希。PDF 不入库。

## 图版署名

各图独立适用原许可。复用时保留来源、作者、相应许可及修改说明。PD 及其适用范围请查图像记录。

- 第 25 页　[EDSAC I，剑桥，1948 年 6 月](https://commons.wikimedia.org/wiki/File:EDSAC_%2819%29.jpg) · Computer Laboratory, University of Cambridge · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)
- 第 28 页　[W. Renwick 与五孔纸带阅读器，1948 年](https://commons.wikimedia.org/wiki/File:EDSAC_%2820%29.jpg) · Computer Laboratory, University of Cambridge · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)
- 第 30 页　[格蕾丝·霍珀，美国海军肖像，1984 年](https://commons.wikimedia.org/wiki/File:Commodore_Grace_M._Hopper%2C_USN_%28covered%29_head_and_shoulders_crop.jpg) · James S. Davis / U.S. Navy · PD
- 第 34 页　[兰利航空研究中心，IBM 704，1957 年](https://commons.wikimedia.org/wiki/File:IBM_Electronic_Data_Processing_Machine_-_GPN-2000-001881.jpg) · NASA / Langley Research Center · PD
- 第 36 页　[计算机历史博物馆 PDP-1 展厅，2014 年](https://commons.wikimedia.org/wiki/File:DEC_PDP-1_Demo_Lab_at_Mountain_View%27s_Computer_History_Museum.jpg) · Alexey Komarov · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- 第 47 页　[Altair 8800 与 33 型电传打字机](https://commons.wikimedia.org/wiki/File:Altair_8800_and_Model_33_ASR_Teletype.jpg) · Tim Colegrove · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- 第 54 页　[丹尼斯·里奇，日本国际奖活动，2011 年](https://commons.wikimedia.org/wiki/File:Dennis_Ritchie_2011.jpg) · Denise Panyik-Dale · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)
- 第 62 页　[计算机历史博物馆藏 Altair 8800，2009 年](https://commons.wikimedia.org/wiki/File:Altair_8800_at_the_Computer_History_Museum%2C_cropped.jpg) · Todd Dailey · [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)
- 第 77 页　[理查德·斯托曼，法国圣艾蒂安，2008 年](https://commons.wikimedia.org/wiki/File:NicoBZH_-_Richard_Stallman_%28by-sa%29_%2810%29.jpg) · NicoBZH · [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)
- 第 107 页　[林纳斯·托瓦兹，德国杜塞尔多夫，2014 年](https://commons.wikimedia.org/wiki/File:LinuxCon_Europe_Linus_Torvalds_03_%28cropped%29.jpg) · Krd / Von Sprat · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
- 第 116 页　[首台 Web 服务器，CERN 展陈，2005 年](https://commons.wikimedia.org/wiki/File:First_Web_Server.jpg) · Coolcaesar · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
- 第 145 页　[开放街图实地调查，菲律宾瓜瓜镇，2013 年](https://commons.wikimedia.org/wiki/File:Guagua_ESSC-OSMPH_Training_field_survey.jpg) · Eugene Alvin Villar (seav) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- 第 206 页　[Raven1，伯克利实验室，说明指向 2012 年，文件日期为 2020 年](https://commons.wikimedia.org/wiki/File:Raven1ST28_June12BWRC.jpg) · Drb333 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- 第 229 页　[歌川广重《富士三十六景》中的江户赏樱图](https://commons.wikimedia.org/wiki/File:Cherry-Blossom-Utagawa-Hiroshige-36-Views-of-Mount_Fuji-Series-7.jpg) · Utagawa Hiroshige · PD
- 第 275 页　[瑞士格劳宾登州，特鲁普春山谷，2007 年](https://commons.wikimedia.org/wiki/File:Val_Trupchun.jpg) · Earth explorer · PD
