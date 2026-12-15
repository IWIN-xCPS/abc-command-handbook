# `&mlgen`

[English](../../en/commands/gia-mlgen.md)

对组合 GIA 随机仿真，生成训练与验证样本。固定随机种子便于复查不同电路版本的预测。

![随机输入样本 → 仿真组合 GIA → 训练集与验证集 · 三个输出文件分别存放训练、验证和测试样本。](../figures/gia-mlgen.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&mlgen -W 1 -S 2 pilot
```

生成文件 · `pilot.test.pla` · `pilot.train.pla` · `pilot.valid.pla`

输出示例

```text
Finished dumping files: "pilot.{train, valid, test}.pla".
```

## 工作原理

示例的 `pilot` 是文件名前缀，一次会产生 `pilot.train.pla`、`pilot.valid.pla` 和 `pilot.test.pla`。分别用来训练、选模型和做最终测试。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&mlgen [-WS num] [-bvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真使用的字数 | 10 |
| `-S num` | 仿真数据的随机种子（num < 10000） | 0 |
| `-b` | 切换使用二进制数据文件 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L107) · [`Abc_CommandAbc9MLGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1826)

处理函数中出现的符号 · [`Gia_ManDumpFiles`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1828) · [`Gia_ManDumpPlaFiles`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1829)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
