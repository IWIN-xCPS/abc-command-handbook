# `exdc_get`

[English](../../en/commands/exdc_get.md)

将附属的外部无关项电路取出作为当前网络，便于单独检查哪些输入被排除。

![附属无关项网络 → 提取掩码逻辑 → 掩码成为当前网络](../figures/exdc_get.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`exdc_set`](exdc_set.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
exdc_set examples/flows/or.blif
exdc_get
print_stats
```

输出示例

```text
gate                          : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## 工作原理

读数变为 `gate` 和 `cube = 2`，对应或门的两条模式 `1-` 与 `-1`。若还需要原与门，应在取出前先备份。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
exdc_get [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L138) · [`Abc_CommandExdcGet`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2376)

处理函数中出现的符号 · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2407)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`exdc_set`](exdc_set.md) · [术语表](../glossary.md)
