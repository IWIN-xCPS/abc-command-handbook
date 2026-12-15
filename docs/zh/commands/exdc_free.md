# `exdc_free`

[English](../../en/commands/exdc_free.md)

移除附在当前网络上的外部无关项，便于恢复按完整输入空间检查的流程。

![带外部无关项的设计 → 移除外部掩码 → 恢复完整输入空间](../figures/exdc_free.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`exdc_set`](exdc_set.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
exdc_free
print_stats
```

输出示例

```text
and2                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## 工作原理

操作后 `print_stats` 只列出 `and2`。原电路的两个输入、一个输出和一个与节点均保留。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
exdc_free [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L137) · [`Abc_CommandExdcFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2320)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2354)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`exdc_set`](exdc_set.md) · [术语表](../glossary.md)
