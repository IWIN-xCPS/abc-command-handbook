# `rewire`

[English](../../en/commands/rewire.md)

在普通工作区通过改接和共享项提取重组逻辑。默认 AIG 模式需先执行 `strash`，可用 `-R 1` 保持原层数上限。

![结构哈希 AIG → 改接并提取共享项 → 用 -R 1 保持深度上限](../figures/rewire.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
rewire -I 2 -T 2
print_stats
```

输出示例

```text
Initial target    :    20 (AND2 =    20 Level =   7)
Iteration       1(1) :    20 (AND2 =    20 Level =   7) -> Iteration       2(1) :    20 (AND2 =    20 Level =   7) -> Total solving time =       0.00 sec
Cumulatively reduced area by 0.00 % (20 -> 20) after 2 iterations.
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  6
```

## 工作原理

示例的面积统计仍是 20 个与节点，而 `print_stats` 显示深度从 7 层降至 6 层。只看面积降幅 0% 会漏掉这次路径缩短。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

```text
rewire [-IEGDFLRMASTV <num>]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 迭代次数 | 100000 |
| `-E <num>` | 要为所有节点添加的扇入总数 | 128 |
| `-G <num>` | 要为单个节点添加的扇入数 | 4 |
| `-D <num>` | 要提取的共享除子数（-1 表示不限） | -1 |
| `-F <num>` | 单节点扇入数上限 | 8 |
| `-S <num>` | 随机种子（0 为随机生成，≥ 1 为用户指定） | 1 |
| `-T <num>` | 超时时间，以秒计（0 表示不限） | 0 |
| `-M <num>` | 优化目标 | AIG |
| `-A <num>` | 选择实验性映射器（0 为 amap，1 为 &nf，2 为 &simap） | 0 |
| `-L <num>` | 局部搜索距离（0 表示不限） | 0 |
| `-R <num>` | 层数约束（0 表示不限，1 表示保持原层数） | 0 |
| `-C <file>` | 指定外部关心集的 AIGER 文件 | — |
| `-V <num>` | 输出详细程度 | 1 |
| `-d` | 切换在映射前执行 dch | 是 |
| `-t` | 切换时序驱动的改接 | 否 |
| `-c` | 检查等价性 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L122) · [`Abc_CommandRewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1914)

处理函数中出现的符号 · [`Abc_ManRewire`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1916) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2035)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [术语表](../glossary.md)
