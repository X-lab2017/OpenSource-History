# 全球开源科技简史 · 第一部 · 知识与创新

王伟 著　｜　内部装订样　｜　2027 年 1 月

## 交印说明

只用 factory 作为书芯。320 页即 160 张书叶，按顺序单页提交，1 页在右，双面长边翻，勿将跨页版拼版印刷。按 TrimBox 成品 500 × 700 pt（约 176.39 × 246.94 mm），四边各留 3 mm 出血。印厂按实际纸张拼版，按原尺寸输出，勿缩放到可打印区域。出血区沿成品边缘续色，抽查篇首色块与阶梯色标的裁切。纸张先试印含深色底、黑白老照片和小号图注的页组。

cover 两页依次为封一、封四，封二、封三本次留白。按选定纸材和装订方式测白样书脊，向印厂索取刀模后另做书脊及完整联封。建议先试装第 14—15 页时间线、第 20—21 页实样和第 34、48 页图版，核实订口损失与纸张透印。使用 RGB 颜色，未指定印厂 ICC 或生成 PDF/X。批量付印前与印厂约定纸白、黑版、总墨量、色彩转换与数码合同样。尚未签印。

reader 含封一、扉页、159 组对页、尾页和封四，共 163 屏。扉页背面说明史料读法，前言 3—6，自序 7—10，阅读指南 11，目录 12—13，时间线 14—15，八篇与结语 16—305，史料与索引 306—319，尾页 320。前言中页码由排版程序更新。第 11 页缩图直接引用第 20—21 页。

## 编辑核对

[定位表](locator.csv) 按词号查书页和评审屏。[图版清单](register.csv) 覆盖 120 条，按词条与图号逐行列出来源。第 088 条为原始样本的像素展示，不按摄影作品计分辨率。另见 [原版图源](plates.csv) 和 [新增 90 项](extra.csv)。两表中 page 是排版中间层页序，正文请以定位表为准。第 008 条附 CHM 第 19 页局部，原页坐标 66,632 至 237,687 pt。第 040 条省去标志文件右侧透明空白。网页转排按原文重新排印，并非当年屏幕截图。图版中的原文主要用于识别，电子版点击可查原件。

仅供内部校阅。新增 72 项标记“商业印刷前核权”，请逐项取得适用授权或改配。其余条目的许可按来源记录，仍需核对署名、传播范围、商标、肖像及版本条件。公开存放的新增图像为 15 份原文件，未改动，出处、作者与许可详见 extra.csv 对应图号。FSF 插图及公报原图见 [FSF 历史](https://www.fsf.org/history/)。适用许可见 [BY 4.0](https://creativecommons.org/licenses/by/4.0/)、[BY-ND 3.0 US](https://creativecommons.org/licenses/by-nd/3.0/us/)、[BY 2.0](https://creativecommons.org/licenses/by/2.0/)、[BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)、[BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/)、[BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)。不同素材各依其原有许可。

## 重建

以 OpenSource-History 仓库为底本，沿用 [前版环境](Compact.md)。从内部编辑包将 edition/atlas/folio 放入同名目录，包含全套新增图版及局部。公开仓库只提供其中可公开分发的部分。进入 edition/atlas 运行下列命令。核对 [打样记录](proofchecks.txt)。输出文件在 build 目录，不提交 PDF。

```sh
SHORT_BOOK=1 python prepare.py
python finalbook.py
python factory.py
python inventory.py
python preflight.py
```
