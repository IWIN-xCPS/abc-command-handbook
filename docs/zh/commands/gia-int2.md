# `&int2`

[English](../../en/commands/gia-int2.md)

增量求解同一个安全性质的插值查询。`-c` 可额外检查插值和不变式。

![插值查询 → 复用增量求解过程 → 用 -c 检查不变式](../figures/gia-int2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&int2 -T 2
print_status
```

输出示例

```text
IMC2: Property disproved.  Time =     0.00 sec
Status = 0  Frames = 2   CEX: Po =   0  Frame =   2  FF = 2  PI = 1  Bit =       5  1s =       3 (100.00 %)
```

## 工作原理

示例的 `Po = 0 Frame = 2` 表示第一个输出在第 2 帧出错。帧从 0 开始，复现时要给出第 0、1、2 帧的输入。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&int2 [-TF <num>] [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | 时间上限，以秒计（0 表示不限） | 0 |
| `-F <num>` | 后缀最大深度（0 表示不限） | 0 |
| `-c` | 切换检查插值和不变式 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L143) · [`Abc_CommandAbc9Int2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1950)

处理函数中出现的符号 · [`Imc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1954) · [`Imc_ManPerform2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1984)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
