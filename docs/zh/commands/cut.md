# `cut`

[English](../../en/commands/cut.md)

枚举 AIG 中叶节点数量受限的可行割，用于分析哪些逻辑锥可由单个 LUT 覆盖。

![以 r 为根的与树 → 在 u 和 v 处切割 → 在 a、b、c、d 处切割 · 设 u = ab、v = cd、r = uv。两组绿色叶节点都足以确定 r。若 K = 2，图中两种选择仅有二叶割满足限制。](../figures/cut.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
cut -K 4
```

输出示例

```text
Cut computation statistics:
Current cuts      =       22. (Trivial = 11.)
Peak cuts         =       33.
…
Map    =     0.00 sec
TOTAL =     0.00 sec
```

## 工作原理

`-K 4` 允许一个割有至多四个叶节点。本例 `Current cuts = 22`，其中 11 个是仅含根本身的平凡割。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
cut [-K num] [-M num] [-tfdxyglzamjvosh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 叶节点数上限，取值 3 至 12 | 5 |
| `-M num` | 每个节点保留的割数上限 | 1000 |
| `-t` | 切换是否计算真值表 | 是 |
| `-f` | 切换是否滤除重复割和被支配的割 | 是 |
| `-d` | 切换是否在全部扇出处理完毕后释放割 | 否 |
| `-x` | 切换是否仅计算有向无环图（DAG）割 | 是 |
| `-y` | 切换是否仅计算树形割 | 否 |
| `-g` | 切换是否仅计算全局割 | 否 |
| `-l` | 切换是否仅计算局部割 | 否 |
| `-z` | 切换是否使用特殊计算方式 | 否 |
| `-a` | 切换是否记录割函数 | 是 |
| `-m` | 切换是否执行以时延为目标的 FPGA 映射 | 否 |
| `-j` | 切换是否移除异或或多路选择器结构引起的扇出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-o` | 源码 · 切换 oracle 选项 | — |
| `-s` | 切换是否构建 6 变量函数库 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L140) · [`Abc_CommandCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2674)

处理函数中出现的符号 · [`Abc_NtkCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2682) · [`Abc_NtkCutsOracle`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2683) · [`Cut_OracleStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2810) · [`Cut_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2811) · [`Cut_OracleStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2816)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
