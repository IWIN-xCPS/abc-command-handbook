# `lutexact2`

[English](../../en/commands/lutexact2.md)

对一般 LUT 拓扑做精确综合，找到解后可替换当前网络。

![目标函数 → 按 LUT 数搜索 → 未决时无法确认最小性 · 若两 LUT 查询超时，那么找到三 LUT 实现只能证明所需数量不超过三个。](../figures/lutexact2.svg)

## 何时用

先保存需要保留的设计。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
lutexact2 -N 4 -M 2 -K 3 8000
```

## 工作原理

最小化模式下每种 LUT 数量有独立预算。若较小规模返回 UNKNOWN，较大规模找到的解只能给出实现成本的上界。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
lutexact2 [-NMKTCSEB <num>] [-Y string] [-rpamckougjbedsvh] [hex]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 输入数，0 至 14 | infer from hex, -Y, or network |
| `-M <num>` | LUT 数量上限，0 至 64，必填 | — |
| `-K <num>` | LUT 输入数上限，2 至 8 | 2 |
| `-T <num>` | 每个 LUT 数量下的 CPU 时间上限，含构造时间 | 0: none |
| `-C <num>` | 每个 LUT 数量下的冲突次数上限 | 0: none |
| `-S <num>` | CaDiCaL 随机种子，0 至 2000000000 | 0 |
| `-E <num>` | 编码方式，0 为混合编码，1 按引脚编码，2 按余因子编码 | 0 |
| `-B <num>` | 每个 LUT 数量下搜索候选解的 CPU 秒数，0 表示关闭 | automatic |
| `-Y <str>` | 按汉明重量递增顺序给出的对称函数值 | — |
| `-r` | 切换是否使用单轨 LUT 级联 | 否 |
| `-p` | 切换是否使用有界分解候选 | 是 |
| `-a` | 切换是否在覆盖上限附近进行完整的三 LUT 测试 | 是 |
| `-m` | 切换是否在 M 以内搜索最小解，指定 -T 时跳过 UNKNOWN 结果 | 否 |
| `-c` | 切换是否用 CaDiCaL 代替 Kissat | 否 |
| `-k` | 切换是否显式选择 Kissat | 否 |
| `-o` | 切换是否进行完整的双 LUT 分解测试 | 是 |
| `-u` | 切换是否利用已验证的输入和节点对称性 | 是 |
| `-g` | 切换是否利用已验证的多组输入同步交换对称性 | 否 |
| `-j` | 切换是否为每个 2 选 1 多路选择器添加两条共识子句 | 否 |
| `-b` | 切换是否使用输出的反向可区分性 | 否 |
| `-e` | 切换是否跳过 Kissat 初始快速消元 | 否 |
| `-d` | 切换是否将经过验证的解写入 lutexact2_*.blif | 否 |
| `-s` | 切换是否仅打印解 | 否 |
| `-v` | 切换是否输出构造与求解统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L73) · [`Abc_CommandLutExact2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2019)

处理函数中出现的符号 · [`Bmc_Lut2Number`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2036) · [`Bmc_Lut2Usage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2062) · [`Abc_TtWordNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2081) · [`Abc_TtCountOnes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2082) · [`Abc_TtSetBit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcLut2.c#L2082)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
