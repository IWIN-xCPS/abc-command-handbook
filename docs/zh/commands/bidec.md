# `bidec`

[English](../../en/commands/bidec.md)

对已有局部 AIG 的节点尝试二分解，将复杂函数拆为两个子函数再组合。

![局部 AIG 函数 → 寻找子函数 g 和 h → 组合 g 与 h](../figures/bidec.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`aig`](aig.md)

## 快速上手

```abc
read examples/pilot.blif
aig
bidec
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  aig  =    20  lev = 7
```

## 工作原理

把 `a ∧ b ∧ c ∧ d` 分成 `a ∧ b` 和 `c ∧ d` 两部分再相与，就是一种二分解。每部分用哪些输入会影响实现成本。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
bidec [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L135) · [`Abc_CommandBidec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2300)

处理函数中出现的符号 · [`Abc_NtkBidecResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2305)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`aig`](aig.md) · [术语表](../glossary.md)
