# `cubeenum`

[English](../../en/commands/cubeenum.md)

枚举二阶魔方从初始布局可达的状态，适合作为状态空间遍历实验。

![二阶魔方初始布局 → 遍历合法转动 → 统计可达布局](../figures/cubeenum.svg)

## 何时用

想观察从同一个初始状态出发，增加一步操作会多出多少种可能时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
cubeenum
```

## 工作原理

`-z` 选择零抑制决策图（ZDD）枚举路径。两条路径都从内置问题出发，无需预先读取电路。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
cubeenum [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-z` | 切换是否使用基于零抑制决策图（ZDD）的算法 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L81) · [`Abc_CommandCubeEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1398)

处理函数中出现的符号 · [`Abc_EnumerateCubeStates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1400) · [`Abc_EnumerateCubeStatesZdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1401)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
