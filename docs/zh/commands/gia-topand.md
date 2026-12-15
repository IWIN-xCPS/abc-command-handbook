# `&topand`

[English](../../en/commands/gia-topand.md)

按组合差异电路顶层的与结构做分解，观察性质目标能否拆成更小的部分。

![组合比较电路 → 分解顶层与结构 → 检查较小的分项](../figures/gia-topand.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
strash -i
&get
&topand
&ps
```

输出示例

```text
Detected      5 AND leaves and      0 CI leaves.
Iter  1 : i/o =     10/      5  ff =      0  and =      18  lev =    7
The AIG cannot be decomposed using AND-decomposition.
Iter  2 : i/o =     10/      5  ff =      0  and =      18  lev =    7
pilot    : i/o =     10/      5  and =      18  lev =    7 (   4.20)  mem = 0.00 MB
```

## 工作原理

本例先识别五个与叶，下一轮报告无法再分解。最终图保留五个输出。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
&topand [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L156) · [`Abc_CommandAbc9Topand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3757)

处理函数中出现的符号 · [`Gia_ManDupTopAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3785)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
