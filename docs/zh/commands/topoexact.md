# `topoexact`

[English](../../en/commands/topoexact.md)

以当前 AIG 为功能目标，在指定 BLIF 拓扑中搜索满足目标的节点函数。

![目标 AIG 与固定 BLIF 拓扑 → 检查输入输出数对应关系 → 综合节点函数](../figures/topoexact.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/lab/and2.blif
strash
topoexact topology.blif
```

## 工作原理

搜索前会核对组合输入、组合输出的数量是否分别匹配。拓扑中任一节点超过六个输入也会触发拒绝。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
topoexact [-TS num] [-avh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | 运行时间上限（秒） | 0 |
| `-S <num>` | SAT 求解器的随机种子 | 0 |
| `-a` | 切换只用与门，禁用异或门 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L77) · [`Abc_CommandTopoExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2170)

处理函数中出现的符号 · [`Abc_NtkTopoExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2172) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2235) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2241) · [`Abc_NtkDupDfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2259)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
