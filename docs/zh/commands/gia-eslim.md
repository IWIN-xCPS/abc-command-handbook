# `&eslim`

[English](../../en/commands/gia-eslim.md)

用 SAT 精确综合改进局部子电路。模式 1 同时限制导出 AIG 的节点数与层数。

![局部子电路 → 编码精确综合问题 → 用 SAT 搜索更小的与反图](../figures/gia-eslim.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&eslim -D 1 -I 2
```

输出示例

```text
Set seed: 191382705
Apply eSLIM (timeout: 1800) 1 times.
Apply inprocessing
…
Delay reduction eSLIM: 0
Delay reduction inprocessing: 3
```

## 工作原理

`-C` 的第一个数限制向输出方向考察的逻辑层数，可选的第二个数限制向输入方向的层数。范围越小，构造局部布尔关系时能看到的上下文越少。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
&eslim [-CDIPRSTVWXZ <num>] [-cfhistx]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C <num> [<num>]` | 只考虑逻辑锥的前 C 层以近似布尔关系 | — |
| `-D <num>` | 延迟模式，0 优化面积，1 在深度约束下优化面积，2 先面积后深度，3 优化深度 | 0 |
| `-I <num>` | 单次 eSLIM 运行的最大迭代次数（0 表示不限） | 0 |
| `-P <num>` | 扩展节点的概率 | 0.50 |
| `-R <num>` | eSLIM 与求解中简化的联合运行次数 | 1 |
| `-S <num>` | 候选子电路的最大规模 | 6 |
| `-T <num>` | 单次 eSLIM 运行的超时时间（秒） | 1800 |
| `-V <num>` | 输出详细程度 | 1 |
| `-W <m> <n>` | 使用 m 个大小为 n 的窗口 | 0, 500 |
| `-X <num>` | 深度优化允许额外使用的最大门数 | 0 |
| `-Z <num>` | 使用固定随机种子 | — |
| `-c` | 切换是否优先选择关键路径上的节点 | 否 |
| `-f` | 切换是否向前扩展根节点 | 否 |
| `-h` | 显示命令用法 | — |
| `-i` | 切换是否在求解过程中执行简化 | 是 |
| `-s` | 切换是否填充子电路 | 否 |
| `-t` | 切换是否使用禁忌表 | 否 |
| `-x` | 允许使用异或门 | 否 |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L82) · [`Abc_CommandAbc9eSLIM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1807)

处理函数中出现的符号 · [`Abc_CommandAbc9Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1985)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
