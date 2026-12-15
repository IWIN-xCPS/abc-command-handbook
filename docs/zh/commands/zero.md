# `zero`

[English](../../en/commands/zero.md)

调整时序 AIG 的状态极性以使用全零初态，便于交给要求零初始化的求解器。

![原寄存器 q 初值为 1 → 改用 z = ¬q 存储 → 在 z 的两侧反相 · 复位时 z 为 0，读出 ¬z 得到原来的 1。每个时钟沿写入 ¬D，外部所见的状态序列保持不变。](../figures/zero.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`init`](init.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
init -S 01
zero
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

若原状态位 `q` 初始为 1，可改存 `¬q` 并相应调整读写逻辑。直接把 `q` 的初值改为 0 则可能改变首帧行为。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
zero [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L108) · [`Abc_CommandZero`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L748)

处理函数中出现的符号 · [`Abc_NtkRestrashZero`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L785)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`init`](init.md) · [术语表](../glossary.md)
