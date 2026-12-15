# `&st`

[English](../../en/commands/gia-st.md)

重新对 GIA 做结构哈希，合并具有相同输入和极性的节点。可选择如何处理显式复用器。

![相同的扇入信号 → 将极性纳入哈希 → 共享一个与门节点 · 对输入排序后，ab 与 ba 的键相同。a ∧ ¬b 带有反相边，必须使用不同的键。](../figures/gia-st.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&st
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

结构哈希以扇入及其反相位作为键。相同键复用同一节点，本例重建后仍有 20 个与节点。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&st [-LM num] [-bacmrusih]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 仅在引用数之和不超过此上限时创建多路选择器 | 2 |
| `-M num` | 创建带有额外主输入的 AIG | 0 |
| `-b` | 切换在输入输出处添加缓冲 | 否 |
| `-a` | 切换附加哈希 | 否 |
| `-c` | 切换折叠层次化 AIG | 否 |
| `-m` | 切换将逻辑转成更大的门 | 否 |
| `-r` | 切换保留映射的 AIG 重新哈希 | 否 |
| `-u` | 切换保留映射的 AIG 去哈希 | 否 |
| `-s` | 切换多路选择器重构 | 否 |
| `-i` | 切换对 AIG 的主输出取反 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L155) · [`Abc_CommandAbc9Strash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3549)

处理函数中出现的符号 · [`Gia_ManDupMuxRestructure`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3551) · [`Gia_ManDupUnhashMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3552) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3629) · [`Gia_ObjFlipFaninC0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3630) · [`Gia_ManDupAddBufs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3635)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
