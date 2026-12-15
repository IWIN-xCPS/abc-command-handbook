# `&miter`

[English](../../en/commands/gia-miter.md)

将当前 GIA 与另一份 AIGER 的对应输出逐对比较，构建差异电路。接下来还需证明差异输出能否为 1。

![比较两个副本 → 相同信号异或相消 → 一个常量输出 · 样例与自身导出文件比较。相同函数异或相消，剩下一个恒零输出。](../figures/gia-miter.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&write orig.aig
&miter orig.aig
&ps
```

生成文件 · `orig.aig`

输出示例

```text
miter    : i/o =      2/      1  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

本例把电路和刚保存的副本作异或。相同信号的异或直接化为 0，因此结果保留一个差异输出，内部却有 `and = 0`。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
&miter [-I num] [-dsptxyzcvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 从末尾开始复制的主输入数 | 0 |
| `-d` | 切换构建双输出比较电路 | 否 |
| `-s` | 切换创建时序比较电路 | 否 |
| `-p` | 切换创建成对比较电路 | 否 |
| `-t` | 切换对双输出比较电路的主输出成对求异或 | 否 |
| `-x` | 切换对双字比较电路的主输出逐位求异或 | 否 |
| `-y` | 切换将双字比较电路转换为双输出比较电路 | 否 |
| `-z` | 切换调整双输出比较电路两侧的顺序 | 否 |
| `-c` | 切换结合关心集复制 AIG | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L118) · [`Abc_CommandAbc9Miter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2144)

处理函数中出现的符号 · [`Gia_ManPairWiseMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2146) · [`Gia_ManDupWithCare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2147) · [`Gia_ManTransformMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2239) · [`Gia_ManTransformMiter2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2244) · [`Gia_ManTransformDualOutput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2249)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [术语表](../glossary.md)
