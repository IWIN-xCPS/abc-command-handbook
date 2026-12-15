# `&sim`

[English](../../en/commands/gia-sim.md)

随机模拟时序差异电路的多个时间帧。若已有候选等价关系，也可利用模拟结果细分候选。

![随机输入序列 → 仿真连续时帧 → 观察比较电路输出](../figures/gia-sim.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&sim -F 4
```

输出示例

```text
No bug detected after simulating 4 frames with 8 words.  Time =     0.00 sec
```

## 工作原理

本例在 4 帧、8 个机器字的模拟中没有观察到错误。更长的轨迹仍未覆盖。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim [-FWNT num] [-mvh] -I <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 32 |
| `-W num` | 仿真使用的字数 | 8 |
| `-N num` | 随机种子（1 ≤ num ≤ 1000） | 0 |
| `-T num` | 近似运行时限（秒） | 60 |
| `-I file` | 可选输入向量文件，每帧一行，每行位数等于主输入数 | — |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L103) · [`Abc_CommandAbc9Sim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1256)

处理函数中出现的符号 · [`Gia_ManSimSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1261) · [`Gia_ManSimSimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1346) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1348) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1351) · [`Gia_ManSimSimulate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1358)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
