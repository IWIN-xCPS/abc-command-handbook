# `%blast`

[English](../../en/commands/word-blast.md)

把字级对象展开成逐位逻辑，在 GIA 工作区查看位级输入输出和与节点数量。

![按字做与 → 逐位配对 → GIA 中的与节点](../figures/word-blast.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

```abc
%read examples/flows/and.v
%blast
&ps
```

输出示例

```text
gate2    : i/o =      2/      1  and =       1  lev =    1 (   1.00)  mem = 0.00 MB
```

## 工作原理

例中的两输入与在展开后只需一个与节点、一层。总线加法则还会引入逐位进位逻辑。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%blast [-ORAM num] [-combpwqaydestrfnizvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 首个要展开的字级主输出编号，从 0 开始 | -1 |
| `-R num` | 要展开的字级主输出总数 | 2 |
| `-A num` | 展开位宽小于此值的加法器，0 表示停用 | 0 |
| `-M num` | 展开位宽小于此值的乘法器，0 表示停用 | 0 |
| `-c` | 切换是否使用未经常量传播和结构哈希的 AIG | 否 |
| `-o` | 切换是否在字级边界增加主输出 | 否 |
| `-m` | 切换是否为设计中的所有乘法器建立盒子 | 否 |
| `-b` | 切换生成按到达时间归约的四进制 Booth 乘法器，改编自 Yeh-Jen 的实现 | 否 |
| `-p` | 切换生成按原固定顺序归约的四进制 Booth 乘法器 | 否 |
| `-w` | 切换生成按到达时间归约的 Wallace 树乘法器 | 否 |
| `-q` | 切换生成不恢复余数法的平方根与除法电路 | 否 |
| `-a` | 切换快速超前进位加法器，与 -b、-p 或 -w 配合时考虑到达时间 | 否 |
| `-y` | 切换除数为 0 的处理条件 | 否 |
| `-d` | 切换构建保留成对输出的多输出差异电路 | 否 |
| `-e` | 切换构建合并各输出字内位的差异电路 | 否 |
| `-s` | 切换生成译码式多路选择器 | 否 |
| `-t` | 切换生成常规多输出差异电路 | 否 |
| `-r` | 切换交错的变量顺序 | 否 |
| `-f` | 切换是否将信号名写入文本文件 | 否 |
| `-n` | 切换改进的位展开流程 | 否 |
| `-i` | 切换位展开后打印输入名 | 否 |
| `-z` | 切换位展开后保存触发器名 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L91) · [`Abc_CommandBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1170)

处理函数中出现的符号 · [`Wlc_NtkPrintInputInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1172) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1173) · [`Wlc_BstParDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1176) · [`Wlc_NtkCollectMultipliers`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1305) · [`Wlc_NtkCollectAddMult`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1312)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
