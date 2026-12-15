# `twoexact`

[English](../../en/commands/twoexact.md)

使用二输入门精确实现给定函数，可提供结构提示以限制搜索范围。

![四输入与函数 → u = a∧b，v = c∧d → 第三个门计算 u∧v](../figures/twoexact.svg)

## 何时用

知道目标函数、想用尽可能少的二输入门实现它时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
twoexact -I 4 -N 3 8000
```

## 工作原理

一个二输入门最多把两个独立分支并为一个。四输入与函数 `8000` 至少需要三个这样的门，先算 `a ∧ b` 和 `c ∧ d` 再相与恰好达到下界。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
twoexact [-INTGCDE <num>] [-S str] [-P str] [-abdconugklmtxvh] <hex>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 输入变量数 | 0 |
| `-N <num>` | 二输入节点数 | 0 |
| `-T <num>` | 运行时间上限（秒） | 0 |
| `-G <num>` | 允许的最大门输入数，仅适用于与非门 | 0 |
| `-S <str>` | 用户提供的结构指引 | unknown |
| `-P <str>` | 固定输入排列，用下划线分隔各个门，星号表示该扇入可自由选择 | 无 |
| `-C <num>` | 要尝试的随机候选排列数 | 0 |
| `-D <num>` | 在每个候选中随机改为星号的固定变量位置数 | 0 |
| `-E <num>` | 与 -x 合用的高频余因子种子节点数 | 0 |
| `-a` | 切换只用与门，禁用异或门 | 否 |
| `-b` | 切换只用与非门 | 否 |
| `-d` | 切换动态添加约束 | 否 |
| `-c` | 切换将 CNF 导出到文件 | 否 |
| `-o` | 切换附加优化 | 否 |
| `-n` | 切换对内部节点排序 | 否 |
| `-u` | 切换使用唯一扇出 | 否 |
| `-g` | 切换是否使用 Gilles Audemard 和 Laurent Simon 开发的 Glucose 3.0 | 否 |
| `-k` | 切换是否使用 Armin Biere 的 Kissat | 否 |
| `-l` | 切换是否使用 Armin Biere 的 Kissat | 否 |
| `-m` | 切换使用 Armin Biere 开发的 CaDiCaL | 否 |
| `-t` | 切换从较小的节点数开始递增尝试，直至 -N 指定的上限 | 否 |
| `-x` | 切换利用余因子种子节点生成候选 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L70) · [`Abc_CommandTwoExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1114)

处理函数中出现的符号 · [`Exa_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1116) · [`Exa_ManExactSynthesis2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1117) · [`Exa_ManExactSynthesis4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1118) · [`Exa_ManExactSynthesis5`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1119) · [`Exa_ManExactSynthesis6`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1120)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
