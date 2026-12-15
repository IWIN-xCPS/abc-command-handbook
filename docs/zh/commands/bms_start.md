# `bms_start`

[English](../../en/commands/bms_start.md)

启动记录最优网络的管理器，可从已有记录文件恢复条目。

![新建或载入记录 → 设定 SAT 冲突预算 → 启动最优网络记录器](../figures/bms_start.svg)

## 何时用

想连续尝试多种综合方案，并在过程中保留较好的网络时，先启动记录。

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

`-C` 控制求解冲突预算。若希望先检查已载入的记录数量，启动后立即运行 `bms_ps`。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
bms_start [-C <num>] [-avwh] [<file>]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C <num>` | 冲突数上限 | 100 |
| `-a` | 切换是否创建 AIG | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L65) · [`Abc_CommandBmsStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L278)

处理函数中出现的符号 · [`Abc_ExactIsRunning`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L280) · [`Abc_ExactStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L281)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
