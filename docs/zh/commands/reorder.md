# `reorder`

[English](../../en/commands/reorder.md)

用筛选法重新排列节点局部 BDD 的变量顺序，尝试减少决策图节点数量。

![从局部 BDD 开始 → 尝试其他变量顺序 → 比较 pilot 的规模 · 改变判定顺序可以影响 BDD 大小，同时保持逻辑函数不变。本例的总数仍是 29。](../figures/reorder.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`bdd`](bdd.md)

## 快速上手

```abc
read examples/pilot.blif
bdd
reorder
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  bdd  =    29  lev = 7
```

## 工作原理

本例重排前后 `bdd` 都是 29。小函数未必能靠换序继续压缩，比较时应同时记录前后读数。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
reorder [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L134) · [`Abc_CommandReorder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2242)

处理函数中出现的符号 · [`Abc_NtkBddReorder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2247)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`bdd`](bdd.md) · [术语表](../glossary.md)
