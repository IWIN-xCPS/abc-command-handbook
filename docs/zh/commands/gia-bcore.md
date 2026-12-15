# `&bcore`

[English](../../en/commands/gia-bcore.md)

针对指定时帧和输出提取有界检查的不可满足核。帧和输出从零编号，实例可满足时没有该核。

![第 F 帧的输出 O → 检查能否置为 1 → 不可满足时提取核 · 子句 x、¬x 和 c 中，前两个已经矛盾。不可满足核无需包含 c。](../figures/gia-bcore.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&bcore -F 2 -O 0 core.txt
```

生成文件 · `core.txt`

## 工作原理

求解器从证明中选出足以推出矛盾的子句。核的大小衡量这份证明用到的子集，不能据此断定它是最小核。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&bcore [-FOTV num] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时帧序号，从 0 开始 | 10 |
| `-O num` | 主输出序号，从 0 开始 | 0 |
| `-T num` | 近似超时时间（秒） | 0 |
| `-V file` | 存放枢轴变量 AIG 编号的文件名 | no pivots |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L146) · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5190)

处理函数中出现的符号 · [`Bmc_ManBCorePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5292)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
