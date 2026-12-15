# `collapse`

[English](../../en/commands/collapse.md)

构造输出的全局 BDD 并折叠网络。限制活跃 BDD 节点数可控制大支撑函数的内存开销。

![多路选择器的两种情况 → 在 a 和 b 之间选择 → 构成以 s 为根的决策图 · 根节点判断 s，图中分支末端表示剩余的子函数。每个输出可折叠为一个节点，但节点内部的决策图可能很大。](../figures/collapse.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `clp`

## 快速上手

```abc
read examples/pilot.blif
strash
collapse
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     3  edge =     18  bdd  =    20  lev = 1
```

## 工作原理

示例的 `nd = 3` 表示三个输出各由一个逻辑节点实现，`bdd = 20` 则计量这些节点的函数表示。单层网络也可能需要较大的 BDD。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
collapse [-B <num>] [-L file] [-rodxvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B <num>` | 折叠过程中活跃 BDD 节点数上限 | 1000000000 |
| `-L file` | 日志文件名 | no logging |
| `-r` | 切换是否动态重排变量 | 是 |
| `-o` | 切换是否反转变量顺序 | 否 |
| `-d` | 切换双轨折叠模式 | 否 |
| `-x` | 切换是否将变量顺序写入 order.txt | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L115) · [`Abc_CommandCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L192)

处理函数中出现的符号 · [`Abc_NtkCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L273) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L276) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L295)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
