# `orpos`

[English](../../en/commands/orpos.md)

将多个输出取或形成单一目标。任意一个原输出为 1 时，新目标就能被触发。

![输出 p 和 q → 任一目标成立即可 → p ∨ q](../figures/orpos.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
orpos
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    1  lat =    0  and =     22  lev =  9
```

## 工作原理

示例从 3 个输出减为 1 个，增加了两个与节点。AIG 可按德摩根律用与门和反相边表示或运算。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
orpos [-rxh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 执行逆变换，即或分解 | 否 |
| `-x` | 切换是否用异或合并主输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

合并后只保留一个输出。`-c` 不是可用的选项，使用 `-x` 可将合并方式改为异或。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L114) · [`Abc_CommandOrPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L415)

处理函数中出现的符号 · [`Abc_NtkCombinePos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L422) · [`Abc_NtkToDarBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L457) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L459) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L460)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
