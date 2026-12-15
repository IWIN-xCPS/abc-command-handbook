# `&syn4`

[English](../../en/commands/gia-syn4.md)

调用第四套 AIG 综合路径。与 &syn3 对照时还应在相同 K 下比较映射规模。

![第四种综合引擎 → 与 &syn3 比较 → 用面积换深度 · 相比 pilot 上的 &syn3，多用一个与节点换来少一层逻辑。可按深度预算取舍。](../figures/gia-syn4.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&syn4
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      21  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

本例得到 21 个与节点、4 层。与第三套流程相比，多一个节点换来少一层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&syn4 [-vwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换附加信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L135) · [`Abc_CommandAbc9Syn4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2917)

处理函数中出现的符号 · [`Gia_ManAigSyn4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2944)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
