# `reset_constr`

[English](../../en/commands/reset_constr.md)

清除会话的当前时序约束管理器，以便换一组约束重新分析。无需提供帮助中列出的文件名。

![当前时序约束 → 清空约束管理器 → 可以载入新约束](../figures/reset_constr.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`read_constr`](read_constr.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
reset_constr
```

## 工作原理

除释放约束管理器外，命令还会清空驱动单元并将最大负载设回 0。换约束后应重新检查这两项假设。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
reset_constr [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令摘要 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L127) · [`Scl_CommandResetConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2196)

处理函数中出现的符号 · [`Scl_ConUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2216)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`read_constr`](read_constr.md) · [术语表](../glossary.md)
