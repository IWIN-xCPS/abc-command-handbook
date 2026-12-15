# `print_constr`

[English](../../en/commands/print_constr.md)

将当前约束管理器中的时序约束写到终端。尽管帮助列出文件参数，打印本身无需文件名。

![约束管理器 → 读取当前设置 → 时序约束清单](../figures/print_constr.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`read_constr`](read_constr.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
print_constr
```

## 工作原理

先看 `.default_input_arrival` 等默认值，再看逐端口的例外。某个输入没有单独列出时，它的到达时间可能与默认值相同。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
print_constr [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令摘要 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L126) · [`Scl_CommandPrintConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2152)

处理函数中出现的符号 · [`Scl_ConGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2154) · [`Scl_ConWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2173)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`read_constr`](read_constr.md) · [术语表](../glossary.md)
