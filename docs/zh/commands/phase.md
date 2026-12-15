# `phase`

[English](../../en/commands/phase.md)

利用周期相位对时序图进行抽象。若在新图上找到反例，可用 `-c` 将轨迹换回原图的时间尺度。

![跳过启动前缀 → 按周期相位抽象 → -c 换回原时间尺度](../figures/phase.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read periodic.aig
phase -F 2
```

## 工作原理

`-P` 可跳过若干启动帧，`-F` 指定抽象帧数。对带启动序列的周期设计，这两个参数分别描述前缀和周期范围。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
phase [-FP <num>] [-ipcvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 要抽象的帧数 | 0 |
| `-P num` | 跳过的前缀帧数 | 0 |
| `-i` | 切换是否忽略初态 | 否 |
| `-p` | 切换是否打印生成器统计 | 否 |
| `-c` | 更新对 phase 变换后新 AIG 求得的反例，使其适用于原图 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L123) · [`Abc_CommandDarPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2840)

处理函数中出现的符号 · [`Abc_NtkPhaseAbstract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2848) · [`Abc_CexTransformPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2926) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2928) · [`Gia_ManFromAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2929) · [`Gia_ManSetFailedPoCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2930)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
