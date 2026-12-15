# `twoexact2`

[English](../../en/commands/twoexact2.md)

从真值表或当前网络构造二输入门综合问题，成功时用找到的实现更新当前网络。

![真值表或当前网络 → 搜索二输入门实现 → 有解时更新当前网络](../figures/twoexact2.svg)

## 何时用

想让新找到的二输入门实现直接成为当前电路时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
twoexact2 -N 3 8000
```

## 工作原理

`-N 3` 默认要求三个门，加入 `-m` 后才把三作为搜索上限。读取十六进制真值表时应保留前导零，以免改变推断出的输入数。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
twoexact2 [-NTSB <num>] [-madckgevh] [hex]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 必填节点数，范围 0 到 64，使用 -m 时表示上限 | — |
| `-T <num>` | 每种节点数的 CPU 时间上限，单位为秒 | 0: unlimited |
| `-S <num>` | 行顺序与求解器的随机种子，范围 0 到 2000000000 | 0 |
| `-B <num>` | 使用 -g 时每种节点数的候选搜索 CPU 秒数，0 表示停用 | 90 |
| `-m` | 切换从覆盖下界开始搜索最小值 | 否 |
| `-a` | 切换仅允许带反相边的与节点 | 否 |
| `-d` | 切换把完整 CNF 写到 twoexact2_*.cnf | 否 |
| `-c` | 切换用 CaDiCaL 求解完整 CNF，代替增量 bsat | 否 |
| `-k` | 切换用 Kissat 求解完整 CNF，代替增量 bsat | 否 |
| `-g` | 切换候选搜索与 CaDiCaL 修复，最多 6 个输入 | 否 |
| `-e` | 切换余因子界和差异子句 | 否 |
| `-v` | 切换输出构造和求解细节 | 否 |
| `-h` | 显示本帮助 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L71) · [`Abc_CommandTwoExact2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2183)

处理函数中出现的符号 · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2192) · [`Bmc_TwoNumber`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2199) · [`Bmc_TwoUsage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2212) · [`Bmc_ExactRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2237) · [`Abc_TtWordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcTwo.c#L2239)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
