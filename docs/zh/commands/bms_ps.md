# `bms_ps`

[English](../../en/commands/bms_ps.md)

查看已启动的精确综合记录器统计，检查最优实现的积累情况。

![精确综合记录器 → 统计求解调用 → 有解、无解与未决次数](../figures/bms_ps.svg)

## 何时用

示例准备步骤 · [`bms_start`](bms_start.md)

## 快速上手

```abc
bms_start
bms_ps
bms_stop
```

输出示例

```text
-------------------------------------------------------------------------------------------------------------------------------
                                    0         1         2         3         4         5         6         7         8     total
-------------------------------------------------------------------------------------------------------------------------------
…
Other     =     0.00 sec (  0.00 %)
ALL       =     0.00 sec (  0.00 %)
```

## 工作原理

刚启动就查询时，SAT、UNSAT、UNDEF 调用数都为 0。UNDEF 单独记录预算内没有结论的查询。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
bms_ps [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L67) · [`Abc_CommandBmsPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L412)

处理函数中出现的符号 · [`Abc_ExactIsRunning`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L414) · [`Abc_ExactStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L415)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`bms_start`](bms_start.md) · [术语表](../glossary.md)
