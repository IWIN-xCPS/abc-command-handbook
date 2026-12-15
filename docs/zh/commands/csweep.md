# `csweep`

[English](../../en/commands/csweep.md)

利用局部割扫描结构哈希网络。分别限制每个割的输入数和每个节点的候选割数。

![哈希 AIG → 枚举至多 K 叶的割 → 扫描局部逻辑锥](../figures/csweep.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
csweep -K 4 -C 8
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

`-K 4 -C 8` 允许每个节点考察至多 8 个割，每个割最多有 4 个叶子。示例仍为 20 个 AND、7 层，扩大搜索范围也未必找到可合并的节点。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
csweep [-C num] [-K num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 割数量上限（C ≥ 2） | 8 |
| `-K num` | 割大小上限（3 ≤ K ≤ 16） | 6 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L104) · [`Abc_CommandCSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L720)

处理函数中出现的符号 · [`Abc_NtkCSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L725)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
