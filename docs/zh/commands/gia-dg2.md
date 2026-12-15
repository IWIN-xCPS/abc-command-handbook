# `&dg2`

[English](../../en/commands/gia-dg2.md)

从至多 16 个输入的组合函数学习多输出电路。质量模式追加 `&dc3`，相同面积时优先较浅实现。

![至多 16 个输入 → 学习决策结构 → 多输出电路](../figures/gia-dg2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dg2
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      29  lev =    9 (   6.67)  mem = 0.00 MB
```

## 工作原理

示例未加 `-q`，和 `&dg` 同样得到 29 个 AND、9 层。若要比较质量模式的额外收益，需使用带 CUDD 的构建。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&dg2 [-fqvh] [file]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 从 IWLS 格式文件读取 | 否 |
| `-q` | 切换是否利用共享的输入输出基进行面积优化 | 否 |
| `-v` | 切换是否显示质量模式进度 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L164) · [`Abc_CommandAbc9DecGraph2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4652)

处理函数中出现的符号 · [`Gia_ManDecGraph2FromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4703) · [`Gia_ManDecGraph2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4705)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
