# `allexact`

[English](../../en/commands/allexact.md)

给定输入数、单门宽度和节点预算，搜索实现十六进制真值表的电路。

![三输入与函数 → 第一个门计算 a∧c → 第二个门再与 b 相与](../figures/allexact.svg)

## 何时用

用 `-e` 可枚举多个解。

## 快速上手

```abc
allexact -I 3 -K 2 -N 2 80
```

生成文件 · `80-2-2.bool`

输出示例

```text
        0    1    2    3
  4    13   14   15    1
  3     8    9   10    0
…
Dumped solution into file "80-2-2.bool".
Added = 0.  Tried = 0.  Total runtime =     0.00 sec
```

## 工作原理

从编号较小的节点往上读，03 计算 `a ∧ c`，04 再与 `b` 相与。两张 `1000` 真值表就实现了三输入与门。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
allexact [-MIKN <num>] [-ianevh] <hex>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M <num>` | 多数函数的支持集大小，覆盖 -I 和 -K | 0 |
| `-I <num>` | 输入变量数 | 0 |
| `-N <num>` | K 输入节点的数量 | 0 |
| `-K <num>` | 节点的扇入数 | 2 |
| `-i` | 切换增量求解 | 否 |
| `-a` | 切换 K = 2 时是否只使用与门 | 否 |
| `-n` | 切换是否按扇入排列节点 | 否 |
| `-e` | 切换是否枚举全部解 | 否 |
| `-g` | 源码 · 切换 Glucose 求解器 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L76) · [`Abc_CommandAllExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1985)

处理函数中出现的符号 · [`Zyx_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1987) · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1990)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
