# `&acec2`

[English](../../en/commands/gia-acec2.md)

利用经检查的算术区域比较组合逻辑。两侧端口按序号匹配，先核对位序。

![按位对齐的电路 → 检查算术区域 → 比较剩余逻辑](../figures/gia-acec2.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&write adder.aig
&acec2 adder.aig
```

生成文件 · `adder.aig`

输出示例

```text
Networks are equivalent.  Time = 0.000 sec.
```

## 工作原理

单文件示例从当前图读第一侧。若改用 `-m`，须先准备无寄存器且输出数为偶数的双输出比较电路。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&acec2 [-CTKW <num>] [-anspmvh] [file1] <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C <num>` | 每次查询的初始 SAT 冲突预算，0 表示不限 | 1000 |
| `-T <num>` | 共享运行时限（秒），0 表示不限 | 0 |
| `-K <num>` | 每个节点保留的割数，范围 1–64 | 16 |
| `-W <num>` | 算术位宽上限，范围 1–65536 | 4096 |
| `-a` | 切换是否使用精确多项式推理 | 是 |
| `-n` | 切换全部算术推理 | 是 |
| `-s` | 切换是否使用原有的组合等价检查扫描引擎 | 是 |
| `-p` | 切换是否选择规范化后新出现的共享根节点 | 是 |
| `-m` | 切换是否检查当前双输出比较电路 | 否 |
| `-v` | 切换详细统计输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L132) · [`Abc_CommandAbc9Acec2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4631)

处理函数中出现的符号 · [`Acec2_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4640) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4669) · [`Acec2_SolveMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4674) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4693) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4696)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [术语表](../glossary.md)
