# `&sim2`

[English](../../en/commands/gia-sim2.md)

对两份 AIGER 施加对应的随机向量，快速寻找行为差异。相同文件可作为端口配对的对照。

![两份 AIGER 电路 → 施加相同仿真向量 → 寻找响应差异](../figures/gia-sim2.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`write_aiger`](write_aiger.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
write_aiger orig.aig
&sim2 -R 2 orig.aig orig.aig
```

生成文件 · `orig.aig`

输出示例

```text
Simulating 2 round with 16 machine words.
Simulation did not detect a bug.  Time =     0.00 sec
```

## 工作原理

两侧必须在同一输入向量下比较。示例两次使用同一份图，可作为检查仿真流程的基准。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim2 [-WRNT num] [-vh] <file1.aig> <file2.aig>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真使用的字数 | 16 |
| `-R num` | 仿真轮数 | 10 |
| `-N num` | 随机种子（1 ≤ num ≤ 1000） | 1 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L104) · [`Abc_CommandAbc9Sim2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1393)

处理函数中出现的符号 · [`Gia_ManSimTwo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1395) · [`Abc_CommandAbc9Cec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1461) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1477) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1483) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1532)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_aiger`](write_aiger.md) · [术语表](../glossary.md)
