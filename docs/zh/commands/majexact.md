# `majexact`

[English](../../en/commands/majexact.md)

用指定数量的三输入多数门实现奇数输入的多数函数。

![输入为 0、1、1 → 两个输入为 1 → 多数门输出 1 · 三输入多数门在至少两个输入为 1 时输出 1。精确综合要同时满足全部八行真值表。](../figures/majexact.svg)

## 何时用

输入规模和门数是两个独立参数。

## 快速上手

```abc
majexact -I 3 -N 1
```

输出示例

```text
The number of parameter variables = 4.
        Node  5
 0 :   .   .   .
…
03 = MAJ( a b c )
Total runtime =     0.00 sec
```

## 工作原理

日志中的 `03 = MAJ( a b c )` 表示一个门就足够。输入 `011` 时有两个 1，输出为 1。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
majexact [-INR <num>] [-fcrgvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 输入变量数 | 3 |
| `-N <num>` | 三输入多数门（MAJ3）节点数 | 1 |
| `-R <num>` | 额外连接数 | 0 |
| `-f` | 切换是否允许常量扇入 | 否 |
| `-c` | 切换是否使用级联拓扑 | 否 |
| `-r` | 切换是否使用随机拓扑 | 否 |
| `-g` | 切换是否使用 Gilles Audemard 和 Laurent Simon 开发的 Glucose 3.0 | 否 |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L68) · [`Abc_CommandMajExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L461)

处理函数中出现的符号 · [`Maj_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L463) · [`Maj_ManExactSynthesis2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L464)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
