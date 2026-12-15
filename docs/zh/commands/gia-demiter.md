# `&demiter`

[English](../../en/commands/gia-demiter.md)

从单输出比较电路拆出差异项，默认尝试分解顶层 OR。结果取决于输入保留的结构。

![单个比较输出 → 拆分顶层或门 → 分离差异项 · 根部能识别出或运算时，可以把两项分别引出。任一项为 1，原输出就为 1。](../figures/gia-demiter.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`balance`](balance.md) → [`miter`](miter.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
&get
&demiter
&ps
```

输出示例

```text
The miter is OR-decomposable into 4 parts.
pilot_pilot_miter : i/o =     10/      4  and =      29  lev =    8 (   7.00)  mem = 0.00 MB
```

## 工作原理

例中的 `OR-decomposable into 4 parts` 对应结果的 4 个输出。任一项为 1 都足以让原比较输出为 1。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
&demiter [-ftdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 将双输出比较电路的两侧分别写入文件 | 否 |
| `-t` | 将双字比较电路的两侧分别写入文件 | 否 |
| `-d` | 把单输出比较电路分解为双输出形式 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L130) · [`Abc_CommandAbc9Demiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3871)

处理函数中出现的符号 · [`Gia_ManDemiterTwoWords`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3914) · [`Gia_ManDemiterDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3916) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3919) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3924) · [`Gia_ManDemiterToDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3940)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`balance`](balance.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
