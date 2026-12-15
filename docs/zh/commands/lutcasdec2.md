# `lutcasdec2`

[English](../../en/commands/lutcasdec2.md)

从输出向输入启发式搜索单轨 LUT 级联，无需求助 SAT。

![四输入与函数 → 首级 r₀ = x₃∧x₂ → 次级 r₁ = x₁∧x₀∧r₀ · 中间结果占用第二级 LUT 的一个输入，另两个输入用来完成四输入与运算。](../figures/lutcasdec2.svg)

## 何时用

限时未找到级联不能排除其存在。

## 快速上手

```abc
lutcasdec2 -K 3 -M 2 -T 1 8000
```

输出示例

```text
Realization of given 4-input function using 2 LUTs of at most 3 inputs:
r0 = 4'b1000( x3 x2 )
r1 = 8'b10000000( x1 x0 r0 )
Verified exhaustively. Heuristic solution; minimum not proved.
Search: 1 groups, 1 residuals. Total runtime = 0.000000 sec
```

## 工作原理

读法是先算 `r0 = x3 ∧ x2`，再算 `r1 = x1 ∧ x0 ∧ r0`。`Verified exhaustively` 表示所有输入赋值都核对过，最少 LUT 数仍需另外论证。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutcasdec2 [-KMBGTSL <num>] [-F file] [-Y string] [-dvh] [hex]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 每个 LUT 的最大输入数，至少为 2 | 6 |
| `-M <num>` | 最大 LUT 数量，范围 1–64 | 64 |
| `-B <num>` | 每层保留的剩余函数数量，范围 1–256 | 16 |
| `-G <num>` | 每个剩余函数尝试的主输入组数，范围 1–65536 | 512 |
| `-T <num>` | 搜索总时限（秒） | 0: unlimited |
| `-S <num>` | 用于复现搜索的随机种子 | 0 |
| `-L <num>` | 使用 -F 时读取的函数数量上限 | 0: all |
| `-F <file>` | 存放十六进制真值表的文本文件，每行一张，可带 0x 前缀 | — |
| `-Y <str>` | 对称函数在汉明重量 0 到 N 时的取值 | — |
| `-d` | 导出已验证的 lutcasdec2_*.blif 和可移植的 Verilog .v 文件 | — |
| `-v` | 打印搜索进度，使用 -F 时逐个打印函数的结果 | — |
| `-h` | 显示本帮助 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L99) · [`Abc_CommandLutCasDec2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1117)

处理函数中出现的符号 · [`Bmc_Cas2Usage`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1156) · [`Bmc_Cas2File`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1167) · [`Abc_TtSymFunGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1177) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1187) · [`Bmc_Cas2ReadHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcCasDec2.c#L1193)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
