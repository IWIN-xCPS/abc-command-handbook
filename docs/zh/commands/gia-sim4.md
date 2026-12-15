# `&sim4`

[English](../../en/commands/gia-sim4.md)

从已到达的状态继续做有界搜索和稀有状态模拟。要求零初态的普通 AIG，且不含约束和盒子。

![全零起点 → 仿真稀有状态 → 从到达状态做有界搜索](../figures/gia-sim4.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&sim4 -T 1
```

输出示例

```text
Problem "pipeline" is SATISFIABLE (solved by sim4). Time = 0.002000 sec
```

## 工作原理

示例日志中的 `SATISFIABLE` 表示找到能触发坏输出的可达轨迹。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim4 [-TFWBCMNR <num>] [-glpvsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | 总实际时间预算，单位为秒 | 60 |
| `-F <num>` | 每轮仿真帧数 | 128 |
| `-W <num>` | 64 位仿真字数上限 | 64 |
| `-B <num>` | 有界模型检查深度，0 表示关闭 | 16 |
| `-C <num>` | 每次有界模型检查的毫秒上限 | 1000 |
| `-M <num>` | 估计的内存预算，单位为 MiB | 512 |
| `-N <num>` | 随机种子 | 1 |
| `-R <num>` | 最大轮数，0 表示按时间限制结束 | 0 |
| `-g` | 切换使用 Glucose 代替 CaDiCaL 执行有界模型检查 | 否 |
| `-l` | 切换门、稀有状态和关系目标 | 是 |
| `-p` | 切换复用符号输入向量 | 是 |
| `-v` | 切换报告每轮进度 | 否 |
| `-s` | 切换是否隐藏最终结果 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L106) · [`Abc_CommandAbc9Sim4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1724)

处理函数中出现的符号 · [`Ssw_Sim4SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1728) · [`Ssw_Sim4Perform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1780) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1788)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
