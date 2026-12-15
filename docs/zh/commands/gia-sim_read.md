# `&sim_read`

[English](../../en/commands/gia-sim_read.md)

为组合图读入仿真向量，输入数量和文件位序必须与生成向量时一致。

![向量文件 → 核对输入数量与顺序 → 保存为仿真向量](../figures/gia-sim_read.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md) → [`&sim_write`](gia-sim_write.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_write input.hex
&sim_read input.hex
&sim_print
```

生成文件 · `input.hex`

输出示例

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Written 1 words of simulation data for 10 objects into file "input.hex".
Read 1 words of simulation data for 10 objects.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
```

## 工作原理

本例从文件恢复 10 个对象各一个机器字。回读后比较签名数量可初步发现位序问题。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim_read [-W num] [-trovh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真使用的字数 | 4 |
| `-t` | 切换生成穷尽仿真数据 | 否 |
| `-r` | 切换颠倒从最高位到最低位的输入顺序 | 否 |
| `-o` | 切换读取输出数据 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L110) · [`Abc_CommandAbc9ReadSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2096)

处理函数中出现的符号 · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2147) · [`Gia_ManSimPatSimOut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2155) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2169)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [`&sim_write`](gia-sim_write.md) · [术语表](../glossary.md)
