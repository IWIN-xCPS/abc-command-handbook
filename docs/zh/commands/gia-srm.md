# `&srm`

[English](../../en/commands/gia-srm.md)

将候选对应关系转成推测归约模型。先用 `&equiv -s` 建立候选。默认生成 `gsrm.aig`，请避免覆盖已有文件。

![候选对应关系 → 构建推测归约模型 → 默认写出 gsrm.aig](../figures/gia-srm.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&equiv`](gia-equiv.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&equiv -s
&srm
```

生成文件 · `gsrm.aig`

输出示例

```text
Performing rounds of random simulation of 20 frames with 100 words.
Random simulation is stopped after 20 rounds.
Speculatively reduced model has no primary outputs.
Speculatively reduced model was written into file "gsrm.aig".
i/o =      1/      2  ff =      2  and =       1  lev =    1
```

## 工作原理

合并候选节点时会建立检查其关系的输出。本例先提示模型缺少主输出，然后仍写出 `gsrm.aig`。文件存在只说明写出步骤完成，还需确认模型中保留了所需的验证目标。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&srm [-A file] [-drsfcvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A file` | 用于写出推测归约模型的文件名 | "gsrm.aig" |
| `-d` | 切换构建双输出比较电路 | 否 |
| `-r` | 切换是否为综合写出归约网络 | 否 |
| `-s` | 切换在内部节点应用推测 | 是 |
| `-f` | 切换过滤冗余等价关系 | 否 |
| `-c` | 切换组合逻辑推测 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L132) · [`Abc_CommandAbc9Srm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3254)

处理函数中出现的符号 · [`Cec4_ManSimulateOnlyTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3310) · [`Gia_ManCombSpecReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3312) · [`Gia_ManSpecReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3320) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3325) · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3328)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&equiv`](gia-equiv.md) · [术语表](../glossary.md)
