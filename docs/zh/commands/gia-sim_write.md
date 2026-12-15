# `&sim_write`

[English](../../en/commands/gia-sim_write.md)

把当前仿真数据写出到文件，按需要选择输入、输出和矩阵转置方式。

![输入或输出样本 → 按需转置矩阵 → 写入向量文件](../figures/gia-sim_write.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_write input.hex
```

生成文件 · `input.hex`

输出示例

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Written 1 words of simulation data for 10 objects into file "input.hex".
```

## 工作原理

本次写出 10 个输入对象各一个字。导入前要对齐每行代表对象还是代表模式。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim_write [-otbvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-o` | 切换写出输出信息 | 否 |
| `-t` | 切换对仿真数据矩阵转置 | 否 |
| `-b` | 切换以二进制或十六进制导出 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L111) · [`Abc_CommandAbc9WriteSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2219)

处理函数中出现的符号 · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2272) · [`Extra_BitMatrixTransposeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2279) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2298)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [术语表](../glossary.md)
