# `&extract`

[English](../../en/commands/gia-extract.md)

在异或密集的组合逻辑中提取可共享子表达式，减少多处重复计算。

![两个异或表达式 → 计算 u = a ⊕ b → 两个输出都复用 u · 只计算一次 u = a ⊕ b，两个输出复用它。加法器示例节省四个与节点，深度保持 18。](../figures/gia-extract.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&extract
&ps
```

输出示例

```text
i/o =     17/      9  and =      68  lev =   18 (  11.78)  mem = 0.00 MB
```

## 工作原理

两个和位若都用到 `a ⊕ b`，就可以只算一次再分送出去。示例加法器从 72 个 AND 减到 68 个，最长路径仍为 18 层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&extract [-K <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 参与提取的门的最小输入数 | 3 |
| `-a` | 切换提取与逻辑或异或逻辑 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L160) · [`Abc_CommandAbc9Extract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4287)

处理函数中出现的符号 · [`Abc_NtkShareXorGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4289) · [`Abc_CommandAbc9Shrink`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4325)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
