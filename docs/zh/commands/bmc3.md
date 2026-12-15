# `bmc3`

[English](../../en/commands/bmc3.md)

动态展开并逐帧求解，可跟踪多个输出各自的反例。独立约束输出需要先折入性质。

![bug.blif 的候选输入 → 逐帧查询坏输出 → 第 2 帧的输出 0 触发 · 每次 SAT 查询都在问，是否存在一串输入让某个输出为 1。找到的反例给出了可供重放的输入序列。](../figures/bmc3.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc3 -F 3
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.02 sec
```

## 工作原理

本例在第 2 帧触发第 0 个输出。要为后续 `dropsat` 保留逐输出反例，需启用全输出求解和反例存储。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
bmc3 [-SFTHGCDJIPQR num] [-LW file] [-axdursgvzh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 起始时间帧 | 0 |
| `-F num` | 时间帧数上限，0 表示不启用 | 0 |
| `-T num` | 运行时间上限（秒） | 0 |
| `-H num` | 每个输出的时间上限（毫秒），配合 -a 使用 | 0 |
| `-G num` | 自上次找到反例以来的时间上限（秒） | 0 |
| `-C num` | 单个输出的冲突次数上限 | 0 |
| `-D num` | 跳帧后的冲突次数上限，0 表示不限 | 0 |
| `-J num` | 跳过的时间帧数，0 表示不跳帧 | 0 |
| `-I num` | 要抽象的主输入数 | 0 |
| `-P num` | 保留的学习子句数上限，0 表示不启用 | 10000 |
| `-Q num` | 清理学习子句时的阈值增量 | 2000 |
| `-R num` | 清理学习子句时的保留百分比 | 80 |
| `-L file` | 日志文件名 | no logging |
| `-W file` | 记录各输出详细信息的日志文件名 | no logging |
| `-a` | 求解所有输出，找到一个满足赋值后继续搜索 | 否 |
| `-x` | 切换是否在求解所有输出时保存反例 | 否 |
| `-d` | 切换是否将已找到满足赋值的输出置为 0 | 否 |
| `-u` | 切换基于结构的或分解 | not |
| `-r` | 切换是否禁用周期性重启 | 否 |
| `-s` | 切换是否使用 Bruno Schmitt 的 Satoko | 否 |
| `-g` | 切换是否使用 Gilles Audemard 和 Laurent Simon 开发的 Glucose 3.0 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-z` | 切换是否隐藏已求解输出的报告 | 否 |
| `-h` | 显示命令用法 | — |
| `-c` | 切换是否使用弗赖堡大学 Armin Biere 的 CaDiCaL | 否 |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L115) · [`Abc_CommandBmc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1412)

处理函数中出现的符号 · [`Abc_NtkDarBmc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1414) · [`Saig_ParBmcSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1422) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1629) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1643) · [`Abc_NtkDropSatOutputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1653)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
