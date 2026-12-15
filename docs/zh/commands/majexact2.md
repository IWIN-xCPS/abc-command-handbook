# `majexact2`

[English](../../en/commands/majexact2.md)

为单调函数搜索正极性的三输入多数门网络。

![十六进制真值表 E8 → 搜索单调函数网络 → 一个多数门就够 · E8 的四个置 1 位对应输入 011、101、110、111，恰好是至少有两个 1 的四种组合。](../figures/majexact2.svg)

## 何时用

十六进制真值表 `E8` 表示三输入多数函数。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
majexact2 -N 1 E8
```

## 工作原理

正极性多数门对每个输入都单调。将某个输入从 0 改为 1 若能令目标函数从 1 降为 0，该目标就不适合这种门集。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
majexact2 [-INTSCEBP <num>] [-fmrckqevuh] [hex]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 输入变量数，0 至 15 | infer from hex/network |
| `-N <num>` | 门数上限，0 至 64 | 1 |
| `-T <num>` | 每个门数下的运行时间上限（秒），0 表示不限 | 0 |
| `-S <num>` | 候选搜索或 CaDiCaL 的随机种子，0 至 2000000000 | 0 |
| `-C <num>` | 每个门数下的冲突次数上限，0 表示不限 | 0 |
| `-E <num>` | 编码方式，0 按引脚，1 按配对，2 使用计数器 | 0 |
| `-P <num>` | 为兼容现有脚本保留的 -B 别名 | — |
| `-B <num>` | 配合 -q，每个节点数下搜索候选解的秒数，0 表示关闭 | 120 |
| `-f` | 切换是否允许常量扇入 | 否 |
| `-m` | 切换是否在 N 以内搜索最小解，指定 -T 时跳过 UNKNOWN 结果 | 否 |
| `-r` | 切换是否将网络限制为级联结构 | 否 |
| `-c` | 切换是否用 CaDiCaL 代替 Kissat | 否 |
| `-k` | 切换是否显式选择 Kissat | 否 |
| `-q` | 切换是否在 SAT 求解前进行有界候选搜索 | 否 |
| `-e` | 切换是否跳过 Kissat 的初始消元 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-u` | 切换是否打破输入和节点的对称性 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L69) · [`Abc_CommandMajExact2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L828)

处理函数中出现的符号 · [`Bmc_Maj2ReadInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L841) · [`Bmc_ExactRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L887) · [`Abc_TtWordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L890) · [`Abc_TtCopy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L891) · [`Abc_TtMinBase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcMajExact2.c#L893)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
