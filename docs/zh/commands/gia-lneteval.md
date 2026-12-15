# `&lneteval`

[English](../../en/commands/gia-lneteval.md)

按当前 GIA 的输出数和指定组宽解释已仿真的输出，计算分类准确率。并列最高时取编号较大的组。

![已保存的输出向量 → 为各输出组评分 → 分类准确率](../figures/gia-lneteval.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&lneteval -O 1 outputs.bin labels.txt
```

## 工作原理

第一个文件应是 `&lnetsim` 写出的二进制输出，第二个文件每行一个十进制类别。每组位编码一个分数，得分最高的组号与标签相等就记一次正确。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&lneteval [-O num] [-vh] <file> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 输出分组大小 | -1 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L117) · [`Abc_CommandAbc9LNetEval`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2772)

处理函数中出现的符号 · [`Gia_ManSimInfoEval`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2774)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
