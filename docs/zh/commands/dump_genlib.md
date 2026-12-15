# `dump_genlib`

[English](../../en/commands/dump_genlib.md)

从当前 SCL 库按转换时间和增益模型派生 GENLIB 文件，便于复用简化门代价。

![SCL 时序表 → 按转换时间与增益建模 → 简化的 GENLIB 文件](../figures/dump_genlib.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
dump_genlib derived.genlib
```

## 工作原理

默认 `-M 4` 会跳过成员不足四个的门类别。若小型库导出的门数偏少，先核对每类有多少种规格，再调低门槛。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
dump_genlib [-SG float] [-M num] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S float` | 生成库使用的输入转换时间参数 | 0.00 |
| `-G float` | 生成库使用的增益参数 | 200.00 |
| `-M num` | 跳过成员数小于此值的门类别 | 4 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L111) · [`Scl_CommandDumpGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L702)

处理函数中出现的符号 · [`Abc_SclDumpGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L763)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [术语表](../glossary.md)
