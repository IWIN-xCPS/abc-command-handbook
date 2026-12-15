# `&decla`

[English](../../en/commands/gia-decla.md)

识别并去除超前进位加法结构，方便后续按加法树分析算术逻辑。

![加法逻辑 → 去除超前进位结构 → 检查加法树](../figures/gia-decla.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&decla
&ps
```

输出示例

```text
Processing tree 0:  Ranks = 8.  Adders = 8.  Leaves = 17.  Roots = 9.
Added 0 adders for replace CLAs.  Time =     0.00 sec
adder8   : i/o =     17/      9  and =      72  lev =   18 (  11.78)  mem = 0.00 MB
```

## 工作原理

`Adders = 8` 统计识别出的加法器，`Added 0 adders` 统计替换时新增的加法器。例中识别出了整条进位链，无须新增单元。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&decla [-bvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换是否处理 Booth 乘法器 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L80) · [`Abc_CommandAbc9Decla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L558)

处理函数中出现的符号 · [`Acec_ManDecla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L584)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
