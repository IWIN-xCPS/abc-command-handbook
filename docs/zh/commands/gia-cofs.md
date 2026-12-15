# `&cofs`

[English](../../en/commands/gia-cofs.md)

按一组变量生成余因子。已知分解顺序时可用 `-u` 通过多路选择器重新组合。

![选定一组变量 → 枚举赋值 → 一组余因子 · 对一个选定变量，每个输出生成两个余因子，因此三个输出变为六个。](../figures/gia-cofs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&cofs -N 1
&ps
```

输出示例

```text
Warning: Cofactoring the first 1 inputs.
pilot    : i/o =     10/      6  and =      24  lev =    6 (   3.50)  mem = 0.00 MB
```

## 工作原理

对一个变量分别取 0 和 1，每个原输出对应两个子函数。示例因此从三个输出变成六个。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&cofs [-VN num] [-luvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-V num` | 求余因子的变量编号，从 0 开始 | 0 |
| `-N num` | 对开头指定数量的输入变量求余因子 | 0 |
| `-l` | 切换是否改为对末尾变量求余因子 | 否 |
| `-u` | 撤销余因子分解，用多路选择器重新组合余因子 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L158) · [`Abc_CommandAbc9Cofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3931)

处理函数中出现的符号 · [`Gia_ManDupCofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3933) · [`Gia_ManDupUnCofs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3934) · [`Abc_CommandAbc9Cof`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3981) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3994)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
