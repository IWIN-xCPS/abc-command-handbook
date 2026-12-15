# `&reachy`

[English](../../en/commands/gia-reachy.md)

用另一套非线性 BDD 可达性引擎验证时序性质。可与 `&reachn` 对照节点预算和收敛情况。

![时序性质 → 非线性 BDD 搜索 → 观察收敛和规模](../figures/gia-reachy.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&reachy -T 2
```

输出示例

```text
The miter is proved unreachable after 1 iterations.  Time =     0.00 sec
```

## 工作原理

默认从初态向前扩展，`-b` 改为从坏状态向后追溯。后向搜索若能到达初态，就说明存在一条违反性质的路径。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&reachy [-BCFT num] [-L file] [-bcryzvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B num` | 引入切点的 BDD 大小上限 | 100 |
| `-C num` | 重新参数化或聚类的 BDD 大小上限 | 500 |
| `-F num` | 可达性计算的最大迭代次数 | 10000000 |
| `-T num` | 近似时间上限，以秒计（0 表示不限） | 0 |
| `-L file` | 日志文件名 | no logging |
| `-b` | 启用后向枚举 | 否 |
| `-c` | 启用重新参数化聚类 | 否 |
| `-r` | 求像前额外重排 BDD 变量 | 否 |
| `-y` | 跳过性质输出检查 | 否 |
| `-z` | 只执行准备阶段，跳过可达性计算 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 源码 · 切换更详细的诊断 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L132) · [`Abc_CommandAbc9ReachY`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3813)

处理函数中出现的符号 · [`Llb_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3822) · [`Abc_CommandAbc9ReachN`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3914) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3927) · [`Llb_Nonlin4CoreReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3928) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3932)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
