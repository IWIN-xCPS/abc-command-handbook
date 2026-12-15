# `aigsim`

[English](../../en/commands/aigsim.md)

对两个组合 AIG 文件做仿真，可按掩码选择输入。只有覆盖全部相关赋值时，仿真一致才足以证明函数相同。

![两个 AIG 与输入掩码 → 施加相同输入模式 → 比较采样输出](../figures/aigsim.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`write_aiger`](write_aiger.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
write_aiger orig.aig
aigsim orig.aig orig.aig
```

生成文件 · `orig.aig`

输出示例

```text
OK patterns=4 rounds=1 time=0.000s
```

## 工作原理

示例电路只有两个输入，因此 `patterns=4` 恰好覆盖 `00`、`01`、`10`、`11`。两个文件相同时，`OK` 可作为读取与比较流程的基本检查。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
aigsim -M <str> [-vh] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M <str>` | 选择仿真输入的掩码 | unused |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L93) · [`Abc_CommandAigSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L223)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_aiger`](write_aiger.md) · [术语表](../glossary.md)
