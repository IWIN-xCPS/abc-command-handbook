# `bdd`

[English](../../en/commands/bdd.md)

将节点的局部函数转成二元决策图，便于后续按变量分支分析逻辑。

![以局部与函数为例 → 分别把 a 固定为 0 和 1 → 仅在 a = 1 时再测试 b · 按照变量取值沿标有 0 或 1 的边前进。a = 0 时结果已确定为 0，a = 1 时结果等于 b。](../figures/bdd.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
bdd
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  bdd  =    29  lev = 7
```

## 工作原理

示例仍有 14 个网络节点，`bdd = 29` 反映内部决策图规模。重排变量时可跟踪这一项。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
bdd [-rsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | **不生效**。不能用它控制 BDD 变量重排。 | — |
| `-s` | 切换是否直接从 SOP 构造 BDD | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L124) · [`Abc_CommandBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1253)

处理函数中出现的符号 · [`Abc_NtkSopToBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1288) · [`Abc_NtkToBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1294)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
