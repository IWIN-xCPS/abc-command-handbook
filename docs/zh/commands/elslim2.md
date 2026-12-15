# `elslim2`

[English](../../en/commands/elslim2.md)

在深度约束下强化 LUT 局部综合。可设 2 到 6 个扇入并调整每个窗口的迭代预算。

![深度上限与 LUT 窗口 → 反复尝试局部综合 → 将深度限制在上限内](../figures/elslim2.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
elslim2 -G 4 -I 2
```

输出示例

```text
elslim2: budget 1800 s, K=4, seed 1
elslim2 K=4: nodes 7 -> 7, levels 3 -> 2, 0.124 s, 2 iterations; iteration limit.
Interrupted synthesis queries: 1; relation attempts: 0
```

## 工作原理

若省略 `-G`，程序沿用输入网络的 LUT 宽度。`-I 2` 让每轮或每个窗口最多尝试两次，并按冲突预算控制单次求解。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
elslim2 [-BCDEGIJLNPQRSTUVWXZz <num>] [-cfhijrstv]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B <num>` | 每种规模基础综合毫秒预算，0 沿用原设置 | 5 |
| `-C <m> [n]` | 用 -r 禁用局部上下文时限制关系的扇入和扇出层数 | — |
| `-D <num>` | 模式 0 面积，1 深度受限的面积，2 先面积再深度，3 深度 | 1 |
| `-E <num>` | 每个割额外使用的现有因子数，0 到 8 | 3 |
| `-G <num>` | LUT 扇入上限，适用于输入网络，2 到 6 | input width |
| `-I <num>` | 每次运行最大迭代数，0 表示不限 | 0 |
| `-J <num>` | 原生 LUT 重构，0 关闭，1 单次，2 自适应，3 到 6 周期性 | 5 |
| `-L <num>` | 按输入层数百分比保护深度收益，0 关闭 | 80 |
| `-N <num>` | 随机种子 | 1 |
| `-P <num>` | 扩展节点的概率 | 0.50 |
| `-Q <num>` | 综合 SAT 设置，0 到 5 为 CaDiCaL，6 为 Glucose3 | 6 |
| `-R <num>` | 共享总预算的运行次数 | 1 |
| `-S <num>` | 每个割的 LUT 数上限 | 4 |
| `-T <num>` | 总经过时间预算，单位为秒，允许小数 | 1800 |
| `-U <num>` | 每个上下文的关系计算秒数 | 1 |
| `-V <num>` | 输出详细程度，0 到 3 | 1 |
| `-W <m> <n>` | 模式 0、1 至多选择 m 个各有 n 个节点的窗口 | — |
| `-X <num>` | 优化深度时允许增加的 LUT 数 | 0 |
| `-Z <num>` | 最大工作核心数 | 1 |
| `-c` | 切换优先选择关键路径 | 否 |
| `-f` | 切换前向扩展 | 是 |
| `-h` | 显示命令用法 | — |
| `-i` | 切换模式 0、1 的原生中间处理 | 是 |
| `-j` | 切换模式 1 面积搜索后的深度细化 | 否 |
| `-r` | 切换有界局部关系 | 是 |
| `-s` | 切换回填被拒绝的割候选 | 否 |
| `-t` | 切换禁忌表 | 是 |
| `-v` | 切换是否穷举布尔关系并在必要时回退到 SAT | 是 |
| `-z <num>` | 包含因子的割输入上限，至少为 -G，最大为 16 | 10 |
| `-0` | 切换是否根据启发式条件提前停止 | 是 |
| `-1 <num>` | 重试或加大搜索力度前，每个根节点评估的割数 | 100 |
| `-/` | 查看完整帮助 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L85) · [`Abc_CommandAbc9elSLIM2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2975)

处理函数中出现的符号 · [`Es2_SetLutParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2980) · [`Es_ReadUnsigned`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2988) · [`Es2_ReadNonnegativeInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2991) · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L3110) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L3110)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`if`](if.md) · [术语表](../glossary.md)
