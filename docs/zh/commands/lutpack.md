# `lutpack`

[English](../../en/commands/lutpack.md)

对映射后的 LUT 网络做局部重写，控制替换区域大小和允许增加的层级。

![局部 LUT 区域 → 用 -L 0 重写 → 不允许增加层数](../figures/lutpack.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

别名与简写 · `lp`

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
lutpack
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    25  lev = 3
```

## 工作原理

默认 `-L 0` 不给替换增加层级的余量。示例仍为 7 个 LUT、3 层，内部函数表示却变为 `aig = 25`，请把它与 LUT 数分开读。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
lutpack [-NQSL <num>] [-szfovwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 结构中的最大 LUT 数量（num ≥ 2） | 4 |
| `-Q <num>` | 最大无扇出锥（MFFC）之外允许的最大 LUT 数量（num ≥ 0） | 3 |
| `-S <num>` | 最多共享的 LUT 输入数（0 ≤ num ≤ 3） | 0 |
| `-L <num>` | 重新综合后允许增加的最大层数（num ≥ 0） | 0 |
| `-s` | 切换是否迭代至结果不再改善 | 是 |
| `-z` | 切换是否允许零收益替换 | 否 |
| `-f` | 切换是否只使用第一个节点和第一个割 | 否 |
| `-o` | 切换是否使用旧实现 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换是否详细打印已分解的函数 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L94) · [`Abc_CommandLutpack`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L412)

处理函数中出现的符号 · [`Lpk_Resynthesize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L522)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
