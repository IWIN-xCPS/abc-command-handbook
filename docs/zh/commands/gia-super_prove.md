# `&super_prove`

[English](../../en/commands/gia-super_prove.md)

组合简化、证明和抽象引擎处理困难的验证目标。先明确性质输出与初态，再分配求解预算。

![验证目标 → 化简与抽象 → 调用证明引擎](../figures/gia-super_prove.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/flows/safe.blif
strash
&get
&super_prove
```

## 工作原理

组合引擎可能在不同模型上分步工作。记录最终状态，并在原设计上核对生成的反例。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&super_prove [-PTM <num>] [-E str] [-uirvsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P <num>` | 并行求解任务数上限，范围为 1 到 256 | 6 |
| `-T <num>` | 总时间上限，单位为秒 | 110 |
| `-M <num>` | 每路有界模型检查预计占用的 MiB，0 表示不限 | 8192 |
| `-E <str>` | 选择单个引擎实验 | auto |
| `-u` | 切换字级差异电路构造和 UFAR、PDR2 | 否 |
| `-i` | 切换时序性质之间的同构共享 | 是 |
| `-r` | 切换不做平衡的重写 | 是 |
| `-v` | 切换报告引擎进度 | 否 |
| `-s` | 切换静默报告结果 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L138) · [`Abc_CommandAbc9SuperProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4264)

处理函数中出现的符号 · [`Cec_ManSuperSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4269) · [`Cec_ManSuperEngineId`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4311) · [`Wlc_NtkPoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4330) · [`Wlc_ObjRange`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4331) · [`Wlc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4331)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
