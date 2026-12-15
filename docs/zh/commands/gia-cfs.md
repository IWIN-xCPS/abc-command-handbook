# `&cfs`

[English](../../en/commands/gia-cfs.md)

用于研究仿真时哪些信号组合很少出现，哪些还没出现过。

## 何时用

想试试相近的操作，可以看 [`&sim`](gia-sim.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

`-U` 和 `-R` 分别描述未出现模式和低频模式的策略。解析器接受这两个数值，但没有相应的结果可比较。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 出现次数上限 | 0 |
| `-N num` | 每个模式的重复次数 | 1 |
| `-U num` | 未出现模式的处理方式 | 2 |
| `-R num` | 罕见模式的处理方式 | 2 |
| `-P num` | 随机翻转概率以 2 为底的对数 | 0.000000 |
| `-r` | 切换是否替换罕见模式 | 否 |
| `-c` | 切换是否插入常量 | 否 |
| `-d` | 切换是否仅使用 DAG 节点 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L127) · [`Abc_CommandAbc9Cfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3725)

处理函数中出现的符号 · [`Extra_CommandCfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3727)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [术语表](../glossary.md)
