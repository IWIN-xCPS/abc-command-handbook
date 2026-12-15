# `&adv_sim_gen`

[English](../../en/commands/gia-adv_sim_gen.md)

为组合 SAT 扫描生成区分节点的仿真向量。轮数和每轮仿真字数分别控制搜索预算。

![候选节点对 → 寻找可区分的输入 → 细分仿真等价类](../figures/gia-adv_sim_gen.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&adv_sim_gen -i 2 -S 4 -F patterns.txt
&ps
```

生成文件 · `patterns.txt`

输出示例

```text
Time elapsed: 0.000000 (implication time 0.000000 - nan successful recursions - nan successful checks)
Written 8 words of simulation data for 10 objects into file "patterns.txt".
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

例中的两轮各用四个仿真字，`patterns.txt` 为每个输入记录八个字。若日志中的成功率为 `nan`，该比值没有有效数值，可从 `Written 8 words` 确认导出。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&adv_sim_gen [-E num] [-O num] [-S num] [-i num] [-t float] [-F file] [-wvV]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-E num` | 不同技术对应的实验编号 | 1 |
| `-O num` | 参考输出位宽 | 2 |
| `-S num` | 每轮随机仿真使用的字数 | 4 |
| `-t float` | 超时时间 | 1000 |
| `-i num` | 随机仿真轮数 | -1 |
| `-F file` | 导出生成向量的文件名 | 无 |
| `-w` | 启用监视列表 | 0 |
| `-v` | 详细输出 | 0 |
| `-V` | 更详细的输出 | 0 |
| `-h` | **仅帮助列出**。显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L115) · [`Abc_CommandAbc9AdvGenSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2586)

处理函数中出现的符号 · [`Cec_SimGenSetParDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2588) · [`Cec_SimGenRun`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2589) · [`Abc_CommandAbc9Fraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2678)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
