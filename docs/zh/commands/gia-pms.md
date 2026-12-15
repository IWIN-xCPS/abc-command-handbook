# `&pms`

[English](../../en/commands/gia-pms.md)

按比较电路各输出是否已化成常零汇总状态。其余输出均标成 sat，命令本身没有重新做 SAT 证明。

![比较电路输出 → 检查是否化为常零 → 其余标 sat，未求解 · 这里只识别常零输出。sat 标签并不表示已找到反例。](../figures/gia-pms.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md) → [`&miter`](gia-miter.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&miter orig.aig
&pms
```

生成文件 · `orig.aig`

输出示例

```text
Status of 1 outputs of the miter: 0=unsat
Total sat = 0. Total unsat = 1.
```

## 工作原理

示例把电路与自身比较，差异输出已化成 0，因而显示 `0=unsat`。若看到 `sat`，需再调用求解器并检查能使该输出为 1 的赋值。

验证状态关联特定设计、输出和求解轮次。状态记录可供脚本在求解后决定下一步。

## 参数

```text
&pms [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

换设计或重新求解时要防止读到上一轮结果。未决、证明成立和发现反例应分别处理。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L127) · [`Abc_CommandAbc9Pms`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2590)

处理函数中出现的符号 · [`Abc_CommandAbc9PFan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2607) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2611) · [`Gia_ObjFaninLit0p`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2616)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [`&miter`](gia-miter.md) · [术语表](../glossary.md)
