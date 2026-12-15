# `splitsop`

[English](../../en/commands/splitsop.md)

将积项数量超过阈值的 SOP 节点拆成较小节点，观察局部规模和逻辑深度如何变化。

![大型 SOP 节点 → 限制每节点的乘积项数 → 多个较小节点](../figures/splitsop.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`collapse`](collapse.md) → [`sop`](sop.md)

## 快速上手

```abc
read examples/pilot.blif
strash
collapse
sop
splitsop -N 3
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     32  cube =    11  lev = 2
```

## 工作原理

`-N 3` 控制单个节点的拆分阈值。示例网络拆成 7 个节点后共有 11 个积项，最深路径有两层逻辑。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
splitsop [-N num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 拆分后的立方体数量上限 | 100 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L139) · [`Abc_CommandSplitSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2598)

处理函数中出现的符号 · [`Abc_NtkSplitSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2600)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`collapse`](collapse.md) · [术语表](../glossary.md)
