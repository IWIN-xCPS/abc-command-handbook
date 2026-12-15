# `miter2`

[English](../../en/commands/miter2.md)

按文件列出的内部节点名称构造专用 miter。先从带有原始名称的 BLIF 逻辑网络开始。

![BLIF 内部节点 → 匹配文件中的节点名 → 专用差异电路](../figures/miter2.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
miter2 nodes.txt
```

## 工作原理

参数是包含节点名的文本文件，原电路来自当前网络。若先改写电路，文件中的内部名称可能已经失效。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
miter2 [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L104) · [`Abc_CommandMiter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L453)

处理函数中出现的符号 · [`Abc_NtkSpecialMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L456)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [术语表](../glossary.md)
