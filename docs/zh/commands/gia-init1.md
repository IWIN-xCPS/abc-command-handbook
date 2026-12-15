# `&init1`

[English](../../en/commands/gia-init1.md)

对初值为 1 的寄存器同时翻转输入和输出极性。用 `&read -s` 读入含非零初值的普通 AIGER，以保留初值向量。

![寄存器初始值为 1 → 同时翻转 D 和 Q 的极性 → 等效的零初态 · 改为存储 ¬Q，同时反相写入值和读出值，保持原有逻辑轨迹。](../figures/gia-init1.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read -s initialized.aig
&init1
```

## 工作原理

把状态位 q 改存为其反相值，原来的 1 就能用 0 表示。读出端恢复极性，写入端也要取反才能保持下一拍的含义。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&init1 [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L143) · [`Abc_CommandAbc9Init1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4874)

处理函数中出现的符号 · [`Gia_ManFlipInit1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L4876)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
