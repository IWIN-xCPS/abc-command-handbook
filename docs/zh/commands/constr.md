# `constr`

[English](../../en/commands/constr.md)

管理验证约束。用 `-N` 指定末尾几个输出为约束时，先核对输出顺序和有效极性。

![三个输出 → 用 -N 1 标记最后一个 → 两个目标和一个约束](../figures/constr.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
constr -N 1
print_stats
```

输出示例

```text
Warning: The network is combinational.
Setting the last 1 POs as constraint outputs.
pilot                         : i/o =   10/    3(c=1)  lat =    0  and =     20  lev =  7
```

## 工作原理

`3(c=1)` 表示三个输出中有一个被标为约束，其余两个仍是普通输出。标记本身没有添加新的输出。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
constr [-FCPN num] [-rpisavh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 考虑的时间帧数上限 | 1 |
| `-C num` | SAT 求解的冲突次数上限 | 1000 |
| `-P num` | SAT 求解传播次数上限 | 1000 |
| `-N num` | 手动将最后指定数量的主输出设为约束 | -1 |
| `-r` | 手动取消约束标记，将相应信号转回主输出 | 否 |
| `-p` | 直接删除约束，省去转回主输出的步骤 | 否 |
| `-s` | 切换是否使用结构检测方法 | 否 |
| `-i` | 切换是否取反已定义的约束 | 否 |
| `-a` | 切换快速蕴含检测 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L86) · [`Abc_CommandConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L429)

处理函数中出现的符号 · [`Abc_NtkDarConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L444) · [`Abc_NtkMakeOnePo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L445) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L544) · [`Abc_NtkDarConstrProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L587) · [`Abc_NtkInvertConstraints`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L590)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
