# `sop`

[English](../../en/commands/sop.md)

把节点局部函数转换成积之和，便于按立方检查覆盖范围或进一步拆分大节点。

![局部函数 → 找出乘积项 → 各乘积项求或](../figures/sop.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`bdd`](bdd.md)

## 快速上手

```abc
read examples/pilot.blif
bdd
sop
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  cube =    17  lev = 7
```

## 工作原理

一个积项可以覆盖多组输入，例如 `1-` 同时覆盖 `10` 和 `11`。示例的 `cube = 17` 是 14 个节点的局部积项总数。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
sop [-C num] [-sdnh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 节点的立方体数量上限 | 1000000 |
| `-s` | 切换从 BDD 转换时对立方体排序 | 是 |
| `-d` | 选用正极性。与 `-n` 同用时，最后指定的模式生效。 | 否 |
| `-n` | 选用负极性。重复指定仍为负极性。 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L123) · [`Abc_CommandSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1164)

处理函数中出现的符号 · [`Abc_NtkFaninSort`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1166) · [`Abc_NtkSortSops`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1214) · [`Abc_NtkBddToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1217) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1222)

[`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`bdd`](bdd.md) · [术语表](../glossary.md)
