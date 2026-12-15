# `&uif`

[English](../../en/commands/gia-uif.md)

在带层次信息的图上加入未解释函数约束，让同一黑盒在相同输入下给出一致的输出。

![同一黑盒的两个实例 → 比较两组输入 → 输入相同时约束输出相同 · 同一个确定性函数在相同参数下必须返回相同值。不同参数仍可能得到相同结果。](../figures/gia-uif.svg)

## 何时用

两个实例看不到内部逻辑，却应当在输入相同时给出相同结果，用它表达这个条件。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&uif
```

## 工作原理

当两个实例调用相同未知函数且输入相等时，约束要求它们给出相同输出。

模块定义可被多个实例共享。层次表示保留实例边界，展平后则用互连把内部节点接到上层。

## 参数

```text
&uif [-bvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换在添加约束时将模块当作黑盒 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

检查顶层和未解析模块。展平后层次名可能变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L96) · [`Abc_CommandAbc9Uif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1195)

处理函数中出现的符号 · [`Gia_ManDupUif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1197) · [`Gia_ManDupBlackBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1198)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
