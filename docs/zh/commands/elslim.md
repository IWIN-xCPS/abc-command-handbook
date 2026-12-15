# `elslim`

[English](../../en/commands/elslim.md)

用 SAT 精确综合替换 LUT 网络中的小区域。指定允许的门扇入数后再比较面积收益。

![小型 LUT 窗口 → SAT 精确综合 → 比较替换前后面积](../figures/elslim.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
elslim -G 4 -D 0 -I 2
```

输出示例

```text
Set seed: 197729166
Apply eSLIM (timeout: 1800) 1 times.
Apply inprocessing
…
Delay reduction eSLIM: 0
Delay reduction inprocessing: 0
```

## 工作原理

`-G 4` 允许新门最多使用四个输入，`-S` 限制每次考虑多少个门。`-D 0` 只优化面积，因此比较结果时还应检查深度是否增加。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
elslim [-CDGIPRSTVWXZ <num>] [-cfhist]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C <m> [n]` | 将关系的扇出范围限制为 m 层，也可将扇入限制为 n 层 | unbounded |
| `-D <num>` | 延迟模式，0 优化面积，1 在深度约束下优化面积，2 先面积后深度，3 优化深度 | 0 |
| `-G <num>` | 每个门允许的最大扇入数（至多 6） | 2 |
| `-I <num>` | 单次 eSLIM 运行的最大迭代次数（0 表示不限） | 0 |
| `-P <num>` | 扩展节点的概率 | 0.50 |
| `-R <num>` | eSLIM 与求解中简化的联合运行次数 | 1 |
| `-S <num>` | 候选子电路的最大规模 | 4 |
| `-T <num>` | 单次 eSLIM 运行的超时时间（秒） | 1800 |
| `-V <num>` | 输出详细程度 | 1 |
| `-W <m> <n>` | 使用 m 个各含 n 个节点的窗口（仅限模式 0） | 0, 500 |
| `-X <num>` | 深度优化允许额外使用的最大门数 | 0 |
| `-Z <num>` | 使用固定随机种子 | random |
| `-c` | 切换是否优先选择关键路径上的节点 | 否 |
| `-f` | 切换是否向前扩展根节点 | 否 |
| `-h` | 显示命令用法 | — |
| `-i` | 切换是否在模式 0 下对 LUT 执行求解中简化 | 是 |
| `-s` | 切换是否填充子电路 | 否 |
| `-t` | 切换是否使用禁忌表 | 否 |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L84) · [`Abc_CommandAbc9elSLIM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2661)

处理函数中出现的符号 · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2859)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [术语表](../glossary.md)
