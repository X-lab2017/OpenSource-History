"""SHARE 与 GM-NAA I/O，四幅原理图。文字与矢量分层排版。"""
from art import *


def _tip(x, y, c, angle=0):
    return pos(p('M-10 -5 L0 0 -10 5 Z', c), x, y, 1, angle)


def _arrow(x, y, end, c):
    return l(x, y, end-7, y, c, 2.2) + _tip(end, y, c)


def _card():
    # 卡面局部，孔位仅为示意。两组孔在左右图完全相同。
    h = 246
    a = r(0, 0, 744, h, N)
    labels = []
    for side, x in enumerate((54, 444)):
        a += poly([(x, 46), (x+17, 29), (x+246, 29),
                   (x+246, 185), (x, 185)], I)
        for k in range(7):
            u = x+33+30*k
            col = 7+k
            move = col-9-side
            if move in (0, 1):
                a += r(u-14, 29, 28, 156, (B, G)[move])
                slots = ((1, 5, 8, 10), (0, 3, 7, 11))[move]
            else:
                slots = {7: (0, 9), 8: (3, 6), 12: (5, 10), 13: (2, 9)}.get(col, ())
            labels.append((u-15, 35, 30, str(col), 15, N))
            for j in range(12):
                y = 69 + j*9.25
                if j in slots:
                    a += r(u-5, y-2.9, 10, 5.8, N)
                else:
                    a += l(u-1, y, u+1, y, N, .8)
        a += l(x+15, 61, x+231, 61, N, 1)
        labels.append((x, 199, 246, ('原来的卡片', '约定的新格式')[side], 17, W))
    a += _arrow(321, 109, 423, G)
    labels.append((308, 73, 128, '右移一列', 17, G))
    return h, a, labels


def _batch():
    # 长度只用于标示有无空档。每一项在两排中保持相同的图形。
    h = 233
    a = r(0, 0, 744, h, N)
    labels = []
    for row, y in enumerate((43, 144)):
        a += l(162, y+26, 681, y+26, W, 1) + _tip(688, y+26, W)
        labels.append((45, y+12, 100, ('轮流上机', '成批处理')[row], 18, W))
        for j, x in enumerate(((166, 362, 558), (166, 275, 384))[row]):
            # 借穿孔卡的切角和孔列辨认三项作业。
            a += poly([(x, y+10), (x+10, y), (x+104, y),
                       (x+104, y+52), (x, y+52)], (B, G, I)[j])
            for m in range(11):
                if m in ((0, 2, 3, 6), (2, 4, 8, 10), (1, 6, 7, 9))[j]:
                    a += r(x+15+m*7, y+40, 3, 6, N)
            labels.append((x, y+6, 104, '作业'+'甲乙丙'[j], 17, N))
        if row == 0:
            for x in (270, 466):
                a += r(x, y+1, 92, 50, N)
                for z in range(9):
                    a += l(x+5+9*z, y+14, x+15+9*z, y+3, F, 1.6)
                    a += l(x+5+9*z, y+49, x+15+9*z, y+38, F, 1.6)
                labels.append((x, y+15, 92, '换人空等', 15, G))
        else:
            a += r(506, y+10, 137, 32, N)
            labels.append((506, y+14, 137, '接着跑下一批', 16, B))
    a += l(56, 119, 688, 119, B, .65)
    return h, a, labels


def _shared():
    h = 259
    a = r(0, 0, 744, h, N)
    # 读卡、磁带机、打印。上方的 SAP 是按需借用的工具，不是第四道必经工序。
    labels = [(123, 15, 498, '需要翻译符号程序时，调用联合飞机公司的 SAP', 16, G)]
    a += l(372, 43, 372, 70, G, 2) + _tip(372, 73, G, 90)
    a += _arrow(218, 124, 295, B) + _arrow(449, 124, 526, G)
    # 输入卡片和读卡机
    for j in range(3):
        y = 66+j*6
        a += poly([(92, y+10), (102, y), (190, y),
                   (190, y+42), (92, y+42)], I, N, 1.7)
    for j in range(10):
        for u in (0, 1):
            if (j+u*3)%4:
                a += r(105+j*8, 85+u*9, 3.6, 6, N)
    a += r(81, 103, 120, 61, B) + r(86, 108, 110, 7, N)
    for j in range(6):
        a += l(94+6*j, 133, 94+6*j, 152, N, 2.6)
    a += o(170, 142, 5, N) + o(186, 142, 5, G, N, 1.8)
    # 一对磁带盘
    a += r(311, 79, 122, 85, I) + r(317, 85, 110, 60, N)
    for x in (346, 398):
        a += o(x, 113, 21, I) + o(x, 113, 6, N) + o(x, 113, 2, G)
        for j in range(5):
            a += o(x+14*cos(j*tau/5), 113+14*sin(j*tau/5), 3.6, N)
    a += l(346, 134, 398, 134, B, 1.7)
    for j in range(12):
        a += r(322+j*8.7, 151, 5, 7, F if j in (3, 10) else N)
    # 连续打印纸
    a += r(543, 102, 120, 62, G) + r(551, 111, 104, 10, N)
    a += r(561, 63, 84, 53, I, N, 1.5)
    for x in (567, 639):
        for j in range(5):
            a += o(x, 70+j*10, 1.55, N)
    for j, q in enumerate((46, 55, 37, 50)):
        a += l(575, 75+9*j, 575+q, 75+9*j, N, 2.2)
    a += r(554, 134, 98, 19, N) + l(565, 143, 641, 143, G, 1.5)
    for x, top, bottom, col in [(141, '输入转换', '北美航空', B), (372, '执行计算', 'IBM 704', I),
                                (603, '输出转换', '通用汽车', G)]:
        labels += [(x-95, 175, 190, top, 18, col), (x-95, 206, 190, bottom, 16, I)]
    return h, a, labels


def _queue():
    h = 245
    a = r(0, 0, 744, h, N)
    labels = []
    for x, name, outcome, c in [(145, '作业甲', '完成', B), (372, '作业乙', '出错', G),
                                (599, '作业丙', '继续运行', B)]:
        labels += [(x-84, 24, 168, name, 17, W), (x-84, 115, 168, outcome, 17, c)]
        a += o(x, 82, 24, c) + o(x, 82, 30, 'none', c, 1)
    a += _arrow(185, 82, 332, W) + _arrow(412, 82, 559, W)
    a += p('M133 81 l8 9 16 -17', 'none', N, 4)
    a += p('M363 73 L381 91 M363 91 L381 73', 'none', N, 4)
    a += p('M592 70 L611 82 L592 94 Z', N)
    # 保留下来的记录，与仍在推进的作业分作两条路径。
    a += l(372, 144, 372, 169, G, 2) + _tip(372, 170, G, 90)
    a += p('M241 177 H268 L279 188 V222 H241 Z', I)
    a += p('M268 178 V189 H278', 'none', N, 1.4)
    for j in range(4):
        a += l(248, 191+7*j, (263, 272, 270, 265)[j], 191+7*j, N, 1.8)
    labels.append((289, 187, 230, '留下出错时的内存记录', 17, G))
    return h, a, labels


def fig(key):
    """返回高度、无根元素的 SVG 内容和相对图框定位的标签。"""
    return dict(card=_card, batch=_batch, shared=_shared, queue=_queue)[key]()
