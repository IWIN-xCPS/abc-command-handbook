# `casexact`

[English](../../en/commands/casexact.md)

精确搜索单轨 LUT 级联，每级只向后传递一个结果。

![首级 LUT 使用 a,b,c → 传递单个信号 r → 次级 LUT 使用 r,d,e · 第二级 LUT 有一个输入用于接收 r，因此两个三输入 LUT 可覆盖五个外部信号。](../figures/casexact.svg)

## 何时用

使用三输入真值表 `80` 时可能异常退出。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
casexact -N 4 -K 3 -M 2 8000
```

## 工作原理

两个三输入 LUT 串接时，第二级有一个引脚接收前级结果，因此最多容纳五个不同的原始输入。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
casexact [-NMKTFUSB <num>] [-Y string] [-P string] [-fmdpjckebqsvh] [hex]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 主输入数，2 至 14，可从真值表、-Y 或当前网络推断 | — |
| `-M <num>` | LUT 数，1 至 64，配合 -m 时为上限，须指定或由 -P 推断 | — |
| `-K <num>` | LUT 输入数，2 至 8，且不得超过 N | 2 |
| `-T <num>` | 每个 LUT 数量下求解器的时间上限（秒） | 0: unlimited |
| `-F <num>` | 要综合的随机函数数量，须指定 -N | — |
| `-U <num>` | 配合 -F，指定函数值为 1 的最小项的确切数量 | random density |
| `-S <num>` | 随机种子，0 至 2000000000 | 0 |
| `-B <num>` | 配合 -q，每个节点数下搜索候选解的秒数，0 表示关闭 | automatic |
| `-Y <str>` | 按汉明重量递增顺序给出的 N+1 个二进制值，定义对称函数 | — |
| `-P <str>` | 指定主输入位置顺序，例如 `K=4`、`M=2` 时可用 `abcd_aef` 或 `a*cd_***` | — |
| `-f` | 切换是否固定一个覆盖全部主输入的随机模板 | 否 |
| `-m` | 切换是否在 M 以内搜索最少的 LUT 数 | 否 |
| `-d` | 切换是否将解写入 casexact_*.blif 和 .v 文件 | 否 |
| `-p` | 切换是否固定交替使用低位和高位主输入组 | 否 |
| `-j` | 切换是否为每个 2 选 1 级间多路选择器添加两条共识子句 | 否 |
| `-c` | 切换是否用 CaDiCaL 代替 Kissat | 否 |
| `-k` | 切换是否显式选择 Kissat | 否 |
| `-e` | 切换是否对共享输入的级间信号做极性归一化 | 否 |
| `-b` | 切换是否在末级加入反向可区分性子句 | 否 |
| `-q` | 切换是否对级联结构和输入位置做引导式试探 | 否 |
| `-s` | 切换是否仅打印解和 -F 的汇总信息 | 否 |
| `-v` | 切换是否打印构造 CNF 与求解的耗时 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L74) · [`Abc_CommandCasExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2538)

处理函数中出现的符号 · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2549) · [`Bmc_CasReadNumber`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2558) · [`Bmc_CasUsage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2589) · [`Bmc_ExactRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2639) · [`Abc_TtSymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCas.c#L2677)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
