# `&scorr2`

[English](../../en/commands/gia-scorr2.md)

从一个入口选择信号对应引擎。本版默认使用第三代实现，比较实验应记录引擎选择。

![时序信号对 → 选择对应引擎 → 检查已证对应的信号对](../figures/gia-scorr2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&scorr2
&ps
```

输出示例

```text
interlock : i/o =      1/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

用 `-o` 切回原增量路径，`-/` 查看扩展选项。先固定归纳帧数再切换引擎。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&scorr2 [-FCSGXP num] [-ovhK/] [-krepcqiDIsY]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 归纳帧数，&scorr3 和 &scorr4 要求至少 1 帧 | 1 |
| `-C num` | 每个节点的冲突数上限 | 100, or 1000 with nonzero -S |
| `-G num` | 前缀帧数，允许使用依赖前缀的不变式 | 0 |
| `-X num` | 有界模型检查的迭代上限和慢速细化阈值 | 0 |
| `-P num` | 兼容旧版的进程数，当前未使用 | 1 |
| `-S num` | &scorr4 单次查询的归纳约束数，1 到 1000000 为上限，-1 表示全部，0 表示关闭 | 0 |
| `-K` | 用 Kissat 严格复核最终不动点 | 否 |
| `-Y` | 切换先 CBS 再按需 TAS 的有界模型检查 | 否 |
| `-D` | 切换持久化动态推测归约模型 | 是 |
| `-p` | 切换对输入 AIG 进行划分 | 否 |
| `-k` | 切换是否只考察常量候选 | 否 |
| `-r` | 切换细化时使用的蕴含环 | 是 |
| `-e` | 切换是否把等价实现保留为结构选择 | 否 |
| `-c` | 切换是否使用基于电路的 SAT 求解器 | 是 |
| `-q` | 切换是否在主输出不再是常量候选时退出 | 否 |
| `-i` | 切换由传递扇出触发的增量重证 | 是 |
| `-I` | 切换持久化事件驱动重仿真 | 是 |
| `-o` | 切换原有的增量式 &scorr2 引擎 | 否 |
| `-s` | 切换在没有实际反例时跳过重仿真 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示用法，-/ 列出全部选项 | — |
| `-/` | 查看完整帮助 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L137) · [`Abc_CommandAbc9Scorr2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4350)

处理函数中出现的符号 · [`Gia_ManScorrDivideTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4352) · [`Cec_ManCorSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4358) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4483) · [`Gia_ManRegBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4483) · [`Gia_ManSweepWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4490)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
