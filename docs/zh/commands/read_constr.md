# `read_constr`

[English](../../en/commands/read_constr.md)

加载标准单元设计的时序约束。新格式通过当前网络的端口名绑定约束，需先读入设计。

![时序约束文件 → 按端口名绑定 → 设计上的约束](../figures/read_constr.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
read_constr -n ports.constr
print_constr
```

## 工作原理

新格式中的 `.input_arrival a 1.5` 为名叫 a 的输入设置到达时间。若网络重命名后出现 `Cannot find input`，先用 `print_io` 对照当前端口。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
read_constr [-nvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 切换使用新约束文件格式 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L124) · [`Scl_CommandReadConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2011)

处理函数中出现的符号 · [`Abc_SclReadTimingConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2014) · [`Scl_ConRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2062) · [`Scl_ConUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L2063)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
