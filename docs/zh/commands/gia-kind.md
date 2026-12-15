# `&kind`

[English](../../en/commands/gia-kind.md)

从全零寄存器初态做有界 k 归纳。达到帧上限仍未闭合归纳步骤时，性质可能保持未决。

![全零初态 → 检查前 k 步 → 尝试归纳证明](../figures/gia-kind.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&kind -F 4
```

输出示例

```text
Kind result = UNSATISFIABLE.  K = 1.  SAT calls = 1.  Time = 0.001000 sec.
```

## 工作原理

`-F 4` 给出搜索上限。本例的 `UNSATISFIABLE` 和 `K = 1` 说明归纳在第一步就闭合了，后续深度无需再试。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&kind [-FCN <num>] [-T <sec>] [-svh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 最大归纳深度 | 4 |
| `-C <num>` | 每次查询的冲突次数上限（0 表示不限） | 2000 |
| `-N <num>` | 输入图的与节点数上限（0 表示不限） | 200000 |
| `-T <sec>` | 总时间上限，向上取整到毫秒（0 表示不限） | 0.25 |
| `-s` | 切换静默报告结果 | 否 |
| `-v` | 切换逐项报告证明义务 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L136) · [`Abc_CommandAbc9Kind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4174)

处理函数中出现的符号 · [`Cec_ManKindSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4179) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4224) · [`Cec_GiaKind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4228)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
