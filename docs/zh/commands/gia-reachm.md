# `&reachm`

[English](../../en/commands/gia-reachm.md)

用依赖矩阵组织 BDD 可达性计算，迭代求后继状态并检查是否到达坏状态。

![依赖矩阵 → 用 BDD 求后继状态 → 检查能否到达坏状态](../figures/gia-reachm.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&reachm -T 2
```

输出示例

```text
The miter is proved unreachable after 1 iterations.  Time =     0.01 sec
```

## 工作原理

依赖矩阵标出哪些转移关系分块会用到同一个变量。处理完最后一个相关分块后即可消去该变量，`-w` 可显示这张矩阵。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&reachm [-TBFCHS num] [-L file] [-ripcsyzvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T num` | 近似时间上限，以秒计（0 表示不限） | 0 |
| `-B num` | 中间 BDD 的节点数上限 | 10000000 |
| `-F num` | 可达性计算的最大迭代次数 | 10000000 |
| `-C num` | 每个簇的最大变量数 | 20 |
| `-H num` | 最多使用的提示数 | 0 |
| `-S num` | 起始提示编号 | 0 |
| `-L file` | 日志文件名 | no logging |
| `-r` | 启用 BDD 变量动态重排 | 是 |
| `-i` | 启用归纳约束提取 | 否 |
| `-p` | 启用内部切点分区 | 否 |
| `-c` | 启用分区聚类 | 否 |
| `-s` | 启用簇调度 | 否 |
| `-y` | 跳过性质输出检查 | 否 |
| `-z` | 只执行准备阶段，跳过可达性计算 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 打印依赖矩阵 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L123) · [`Abc_CommandAbc9ReachM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3348)

处理函数中出现的符号 · [`Llb_ManModelCheckGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3354) · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3357) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3490)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
