# `&simrsb`

[English](../../en/commands/gia-simrsb.md)

根据组合图中的仿真数据尝试重代入。先生成向量，参数字母以处理函数识别的 -N 为准。

![仿真向量 → 比较内部信号响应 → 尝试重代入](../figures/gia-simrsb.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sim_gen
&simrsb
```

输出示例

```text
Generated 256 random patterns (4 64-bit data words) for each input of the AIG.
Simulating 256 patterns leads to 30 unique objects (100.00 % out of 30). Const0 = 0. Const1 = 0.
Can resubstitute 3 nodes (15.00 % out of 20) (Bufs = 3 Invs = 0)  Time =     0.00 sec
```

## 工作原理

256 个模式筛出 3 个可能重代入的节点。候选数参数为 `-N`，正式替换前要核验功能。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&simrsb [-N num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 源码 · 候选数，初值 32。帮助误标为 `-C` | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |
| `-C num` | **仅帮助列出**。要尝试的候选数量 | 32 |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L77) · [`Abc_CommandAbc9SimRsb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1080)

处理函数中出现的符号 · [`Gia_ManSimRsb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L1082)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [术语表](../glossary.md)
