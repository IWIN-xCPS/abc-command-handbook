# `&sresub`

[English](../../en/commands/gia-sresub.md)

以归纳和可观测无关条件检查时序重代入。输入应为不带盒子、缓冲或选择的普通 GIA。

![候选信号复用方案 → 测试可观察差异 → 通过归纳法验证](../figures/gia-sresub.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&sresub -f 1
&ps
```

输出示例

```text
pipeline : i/o =      1/      1  ff =      2  and =       1  lev =    1 (   0.33)  mem = 0.00 MB
```

## 工作原理

某个局部差异若在可达状态下始终无法传播到观察点，替代信号仍可保持外部行为。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&sresub [-f num] [-c num] [-spvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f num` | 严格模式和可观测无关条件模式的归纳深度 | 1 |
| `-c num` | 严格模式和可观测无关条件模式的 SAT 冲突上限 | 100 |
| `-s` | 只运行严格模式 | — |
| `-p` | 打印 Build 阶段的精确缩减量 | — |
| `-v` | 打印候选发现和证明的详细诊断 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L140) · [`Abc_CommandAbc9Sresub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4693)

处理函数中出现的符号 · [`Cec_ManTranSetRoute3Params`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4699) · [`Gia_ManBoxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4726) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4726) · [`Gia_ManHasChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4727) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4728)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
