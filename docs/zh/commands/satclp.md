# `satclp`

[English](../../en/commands/satclp.md)

用 SAT 把多层网络折叠到积之和表示。可限制覆盖大小与冲突次数，避免展开代价过高。

![输入多层 AIG → 为每个输出寻找乘积项 → pilot 最终只有一层逻辑 · 例如 11– 覆盖 a·b，与 c 取值无关。下方 pilot 实测的三个输出函数共含九个乘积项。](../figures/satclp.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
satclp
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     3  edge =     18  cube =     9  lev = 1
```

## 工作原理

示例的三个输出各由一个逻辑节点驱动，`cube = 9` 统计这些输出函数总共使用的积项。单层覆盖的开销受积项数影响，单看节点数容易低估。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
satclp [-CLZ num] [-crsvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 单个输出的乘积项之和（SOP）规模上限 | 0 |
| `-L num` | 单次 SAT 调用允许的冲突数 | 1000000 |
| `-Z num` | 最大输出的代价上限 | 20000000 |
| `-c` | 切换规范化不可约乘积项之和（ISOP）计算 | 否 |
| `-r` | 切换反向变量顺序 | 否 |
| `-s` | 切换计算共享 CNF，仅适用于非规范模式 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L116) · [`Abc_CommandSatClp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L324)

处理函数中出现的符号 · [`Abc_NtkCollapseSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L408) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L411)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
