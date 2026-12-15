# `renode`

[English](../../en/commands/renode.md)

利用割选择把 AIG 重组为更大逻辑节点。可分别以积之和立方项数或 BDD 节点数作为代价。

![AIG 的割 → 按代价选择割 → 重组为多输入逻辑节点](../figures/renode.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `ren`

## 快速上手

```abc
read examples/pilot.blif
strash
renode -K 4
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    12  edge =     28  aig  =    20  lev = 5
```

## 工作原理

`-K 4` 把每个新节点的割限制在四个叶子以内。示例得到 `nd = 12`、`lev = 5`，选割时默认考虑因式分解后的文字数，目标与直接最小化 LUT 个数不同。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
renode [-KCFA <num>] [-sbciav]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 重新划分节点时的割大小上限，取 3 到 15 | 8 |
| `-C <num>` | 每个节点使用的最大割数（0 < num < 2^12） | 4 |
| `-F <num>` | 面积流恢复轮数，允许为 0 | 1 |
| `-A <num>` | 精确面积恢复轮数，允许为 0 | 1 |
| `-a` | 切换面积优先映射 | 否 |
| `-b` | 切换以 BDD 节点数代替因式分解式文字数作为目标 | 否 |
| `-s` | 切换以 SOP 立方体数量代替因式分解式文字数作为目标 | 否 |
| `-c` | 切换以 CNF 子句数代替因式分解式文字数作为目标 | 否 |
| `-i` | 切换以多值 SOP 规模代替因式分解式文字数作为目标 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L118) · [`Abc_CommandRenode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L563)

处理函数中出现的符号 · [`Abc_NtkRenode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L574)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
