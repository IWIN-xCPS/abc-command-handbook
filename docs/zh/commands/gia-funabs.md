# `&funabs`

[English](../../en/commands/gia-funabs.md)

按选定输入的余因子类别抽象单输出组合函数。至少保留一个未抽象输入。

![选定部分输入 → 按余因子分类 → 抽象各类 · 前两个变量有四种赋值，却只留下两种不同的余函数。](../figures/gia-funabs.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&cone`](gia-cone.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&cone -O 0
&funabs -v 0 1
&ps
```

输出示例

```text
Abstracting variables: Vector has 2 entries: { 0 1 }
2 -> 2: 0001
Generated AIG with 3 inputs and 8 nodes representing 2 PIs with 2 columns.
pilot    : i/o =      3/      1  and =       8  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

在八输入与函数中固定前两个变量，`00`、`01`、`10` 都留下常量 0，只有 `11` 留下其余六个变量的与。四种赋值因此只需区分两类。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&funabs [-KR num] [-epvh] <node1> <node2> ... <nodeN>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 主输入数 | 6 |
| `-R num` | 要尝试的随机 K 元集合数量 | 0 |
| `-e` | 切换是否枚举指定大小的绑定集 | 否 |
| `-p` | 切换是否只打印统计 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L171) · [`Abc_CommandAbc9FunAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5237)

处理函数中出现的符号 · [`Gia_ManDupEncode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5239) · [`Gia_ManCofClassPattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5240) · [`Gia_ManCofClassRand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5241) · [`Gia_ManCofClassEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5242)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`&cone`](gia-cone.md) · [术语表](../glossary.md)
