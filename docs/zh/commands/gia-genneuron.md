# `&genneuron`

[English](../../en/commands/gia-genneuron.md)

从十六进制权重和偏置生成单个神经元电路。

![十六进制权重与偏置 → 编码加权和 → 单个神经元电路](../figures/gia-genneuron.svg)

## 何时用

每行一个权重，最后一行给出偏置。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&genneuron -I 4 -K 4 weights.txt
```

## 工作原理

若文件有 3 个权重和一项偏置，`-I 4` 会创建 12 个输入位。偏置是计算中的常量，不另占输入引脚。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genneuron [-IK <num>] [-dvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 每个输入的位宽 | undefined |
| `-K num` | 用于组织逻辑结构的 LUT 大小 | undefined |
| `-d` | 切换是否导出 RTL Verilog | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L84) · [`Abc_CommandAbc9GenNeuron`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L826)

处理函数中出现的符号 · [`Gia_ManGenNeuron`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L828) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L882) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L882)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
