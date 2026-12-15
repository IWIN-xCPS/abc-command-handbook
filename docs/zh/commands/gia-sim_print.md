# `&sim_print`

[English](../../en/commands/gia-sim_print.md)

对已保存的仿真向量做统计。尽管帮助提到写文件，该处理函数调用的是 Gia_ManSimProfile。

![已保存的仿真向量 → 分析向量分布 → 查看向量统计](../figures/gia-sim_print.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&sim_gen`](gia-sim_gen.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sim_gen -W 1
&sim_print
```

输出示例

```text
Generated 64 random patterns (1 64-bit data words) for each input of the AIG.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
Simulating 64 patterns leads to 28 unique objects (93.33 % out of 30). Const0 = 2. Const1 = 0.
```

## 工作原理

样例中 30 个对象得到 28 种不同签名。样本签名相同的节点还需要进一步判等。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&sim_print [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L112) · [`Abc_CommandAbc9PrintSim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2346)

处理函数中出现的符号 · [`Gia_ManSimProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2348)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&sim_gen`](gia-sim_gen.md) · [术语表](../glossary.md)
