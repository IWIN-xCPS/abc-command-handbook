# `&rpm`

[English](../../en/commands/gia-rpm.md)

通过割上的取值范围等价检查寻找更紧凑的结构参数化，适合在验证前缩减输入表示。

![割上的可达取值 → 检查取值范围等价性 → 尝试减少参数](../figures/gia-rpm.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&rpm -C 4
&ps
```

输出示例

```text
interlock : i/o =      1/      1  ff =      2  and =       3  lev =    1 (   1.00)  mem = 0.00 MB
```

## 工作原理

若一组输入只通过 `a AND b` 影响下游，该信号的取值范围是 0 和 1，可考虑用一个自由位表示。多个割信号还需保持它们能同时取得的值组合。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&rpm [-C num] [-navwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 检查取值范围等价时的最大割大小 | 16 |
| `-n` | 切换朴素重新参数化方法 | 否 |
| `-a` | 切换旧算法 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L142) · [`Abc_CommandAbc9Rpm`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4150)

处理函数中出现的符号 · [`Gia_ManDupReplaceCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4152) · [`Abs_RpmPerformOld`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4201) · [`Abs_RpmPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L4203)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
