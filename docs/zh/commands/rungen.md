# `rungen`

[English](../../en/commands/rungen.md)

对一组随机布尔函数执行给定脚本，用固定种子和相同输入规模比较流程。

![随机种子与输入数 → 生成随机函数 → 逐个执行脚本](../figures/rungen.svg)

## 何时用

比较两个脚本时，用同一批随机函数作为输入。

## 快速上手

```abc
rungen -I 4 -R 3 -C print_stats
```

输出示例

```text
Synthesizing 3 random 4-variable functions with 10 positive minterms using script "print_stats".
ex                            : i/o =    4/    1  lat =    0  nd =     1  edge =      4  cube =    10  lev = 1
ex                            : i/o =    4/    1  lat =    0  nd =     1  edge =      4  cube =    10  lev = 1
ex                            : i/o =    4/    1  lat =    0  nd =     1  edge =      4  cube =    10  lev = 1
Nodes   1 :   Functions   3   Ratio 100.00 %
Total time =     0.00 sec
```

## 工作原理

`-I 4` 给出 16 种输入组合，默认从中选择 10 个让输出为 1。`-R 3` 对三个随机函数各运行一遍指定脚本。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
rungen [-IMRS num] [-C script] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 输入变量数 | 10 |
| `-M <num>` | 随机函数中取值为 1 的最小项数 | 10 |
| `-R <num>` | 要尝试的随机函数数量 | 10 |
| `-S <num>` | 随机种子 | 0 |
| `-C <num>` | 要执行的脚本 | provided by the user |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L70) · [`Abc_CommandRunGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L188)

处理函数中出现的符号 · [`Acb_NtkRunGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L190)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
