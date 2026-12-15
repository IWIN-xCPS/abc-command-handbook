# `eliminate`

[English](../../en/commands/eliminate.md)

把内部节点函数代入扇出节点以减少逻辑层次。控制代入后的支撑规模可限制局部函数膨胀。

![x = a∧b，y = x∧c → 把 x 代入 y → y = a∧b∧c · 若没有其他节点需要 x，代入后可以删除这个中间信号。新函数直接依赖三个输入。](../figures/eliminate.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `el`

## 快速上手

```abc
read examples/pilot.blif
eliminate
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     9  edge =     24  aig  =    20  lev = 4
```

## 工作原理

把 `x = ab` 代入 `y = xc` 后，`y` 直接依赖三个输入。示例从 14 个节点、7 层变为 9 个节点、4 层，代价是部分节点的扇入增加。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
eliminate [-VNI <num>] [-grsvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-V <num>` | SIS 的 eliminate 命令使用的 value 参数 | -1 |
| `-N <num>` | 折叠后单个节点的最大支撑规模 | 12 |
| `-I <num>` | 最大迭代次数 | 1 |
| `-g` | 切换是否使用忽略 value 参数的贪心消元 | 否 |
| `-r` | 按逆拓扑顺序处理 | 否 |
| `-s` | 切换是否消去相似节点 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L122) · [`Abc_CommandEliminate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1173)

处理函数中出现的符号 · [`Abc_NtkEliminate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1184) · [`Abc_NtkEliminate1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1185) · [`Abc_NtkEliminateSpecial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1186)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
