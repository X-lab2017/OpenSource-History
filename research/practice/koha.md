# 实证小史　只数补丁会漏掉谁

[目录](README.md) · [案例](cases.md) · [对读](comparisons.md) · [关系](relations.md) · [来源](sources.md) · [反查](index.md) · [实证](koha.md)

选取 2018—2026 年连续九个 .05.00 主版。按英文发布说明的两组个人致谢，去掉行尾次数，统一 NFC、大小写和连续空白，保留重音、次序和别名。在每一版内对补丁与测试名单各自去重，再求交集和并集。

**九版合计 1,081 条署名与版本的组合，其中 439 条只列在测试栏，占 40.6%。** 只看补丁会漏掉这些署名。一个署名可以在不同版本出现。名单不证明独立人数、职业、工时或志愿身份。

| 固定版本 | 补丁 | 测试 | 两者 | 仅补丁 | 仅测试 | 并集 | 次年再见 | 次年补丁 |
|---|---|---|---|---|---|---|---|---|
| [18.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_18_05_00.md) | 69 | 80 | 40 | 29 | 40 | 109 | 13 | 0 |
| [19.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_19_05_00.md) | 71 | 99 | 47 | 24 | 52 | 123 | 22 | 7 |
| [20.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_20_05_00.md) | 79 | 101 | 48 | 31 | 53 | 132 | 15 | 3 |
| [21.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_21_05_00.md) | 67 | 82 | 41 | 26 | 41 | 108 | 13 | 3 |
| [22.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_22_05_00.md) | 64 | 70 | 32 | 32 | 38 | 102 | 13 | 2 |
| [23.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_23_05_00.md) | 65 | 81 | 39 | 26 | 42 | 107 | 18 | 2 |
| [24.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_24_05_00.md) | 68 | 96 | 38 | 30 | 58 | 126 | 21 | 8 |
| [25.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_25_05_00.md) | 75 | 89 | 42 | 33 | 47 | 122 | 16 | 2 |
| [26.05.00](https://github.com/Koha-Community/Koha/blob/1ace75d7f19a8e45d2cecf51edfc50bb33c331df/misc/release_notes/release_notes_26_05_00.md) | 84 | 109 | 41 | 43 | 68 | 152 | — | — |

以每一行仅测试署名为起点，匹配次年同系列版的两栏。前八版 371 条记录中，131 条在次年两栏之一再见，27 条在补丁栏。它们可能早就写过补丁。只有单一时间切片，无法估计转岗或流失率。

如果要求名字中至少有一个空格，只列在测试栏的比例变成 410 / 1,044，约 39.3%。这项敏感性检查不能消除同名、异名或记载不全。另有 184 行新功能资助致谢，早期与后期措辞不同，行数不代表独立机构数。

[原始汇总表](koha.csv) · [复算程序](koha.py) · [返回案例](cases.md#c11)
