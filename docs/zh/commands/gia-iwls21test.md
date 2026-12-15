# `&iwls21test`

[English](../../en/commands/gia-iwls21test.md)

按 IWLS 2021 竞赛数据格式测试分类电路。

![IWLS 2021 样本 → 仿真分类电路 → 对照预测标签](../figures/gia-iwls21test.svg)

## 何时用

要求组合电路有十个输出，可直接提供 AIGER 和数据文件。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&iwls21test classifier.aig samples.bin
```

## 工作原理

只给一个文件时，命令用当前 GIA 评估该数据集。给两个文件时，命令临时读入第一个文件的电路，评估完成后释放它。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
&iwls21test [-vh] [-D file] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D file` | 写入统计信息的文件名 | 无 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L109) · [`Abc_CommandAbc9Iwls21Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1996)

处理函数中出现的符号 · [`Gia_ManTestWordFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1998) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2030) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2041)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [术语表](../glossary.md)
