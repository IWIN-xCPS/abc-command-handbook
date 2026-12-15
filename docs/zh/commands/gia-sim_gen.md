# `&sim_gen`

[English](../../en/commands/gia-sim_gen.md)

为组合 GIA 生成成组的输入仿真位。每个 64 位字并行存放 64 组赋值的同一输入。

![64 组输入赋值 → 每组取同一输入的一位 → 每个输入打包成一个字 · 图中只展示三组赋值。每个输入字的同一位 i 拼成第 i 组输入。](../figures/gia-sim_gen.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_print
```

输出示例

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
```

## 工作原理

本次每个输入生成一个机器字，对应 64 组并行模式。每个字的同一位组成一组输入。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim_gen [-WR num] [-sdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真信息所用的 64 位字数 | 4 |
| `-R num` | 定义搜索范围的稀有度参数 | -1 |
| `-s` | 切换通过 SAT 改进现有向量 | 否 |
| `-d` | 切换对现有向量执行一次改进 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L113) · [`Abc_CommandAbc9GenSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2401)

处理函数中出现的符号 · [`Gia_ManSimProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2403) · [`Gia_ManPatSatImprove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2404) · [`Gia_ManPatDistImprove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2405) · [`Gia_ManPatRareImprove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2406) · [`Abc_Random`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2489)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
