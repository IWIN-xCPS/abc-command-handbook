# `write_constr`

[English](../../en/commands/write_constr.md)

将当前约束管理器中的时序设置导出到 `.constr` 文件，保留可重新读入的约束快照。

![现有时序约束 → 写出约束设置 → 可复用的 .constr 文件](../figures/write_constr.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`read_constr`](read_constr.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
write_constr snapshot.constr
```

## 工作原理

省略文件名时，命令从原约束文件名派生 `_out.constr`。写出的数值保留两位小数，若需保存更高精度应同时保留原文件。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
write_constr [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令摘要 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L125) · [`Scl_CommandWriteConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2089)

处理函数中出现的符号 · [`Scl_ConGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2091) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2116) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2123) · [`Scl_ConWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2124)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`read_constr`](read_constr.md) · [术语表](../glossary.md)
