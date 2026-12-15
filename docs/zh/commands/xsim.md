# `xsim`

[English](../../en/commands/xsim.md)

用 0、1 和未知值 X 仿真时序 AIG，观察输入或状态的不确定性如何传播。

![初态 00，与输出为 0 → 状态 X0，与输出为 0 → 状态 XX，与输出为 X · X 表示未知。第 1 帧与门的另一个输入仍为 0，输出确定为 0。到第 2 帧，两路输入都未知。](../figures/xsim.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
xsim -F 3 -i
```

输出示例

```text
Frame : Inputs : Latches : Outputs
 0 : x : 00 : 0
 1 : x : x0 : 0
 2 : x : xx : x
```

## 工作原理

本例寄存器从 `00` 经 `x0` 变成 `xx`。第 1 帧仍有一个确定的 0 足以令与门输出为 0，到第 2 帧输出才变成未知。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
xsim [-F num] [-isvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 10 |
| `-i` | 切换输入的未知值 X 表示 | 否 |
| `-s` | 切换状态的未知值 X 表示 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L94) · [`Abc_CommandXsim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L284)

处理函数中出现的符号 · [`Abc_NtkXValueSimulate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L292)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
