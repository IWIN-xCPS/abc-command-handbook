# `&frames`

[English](../../en/commands/gia-frames.md)

把连续时帧展开为组合逻辑。选择是否初始化寄存器会改变第一帧允许的状态。

![寄存器初始值 → 连接相邻时帧 → 展开成组合电路 · 下一帧的状态由上一帧寄存器输入决定。示例每帧引出一个输入和一个输出。](../figures/gia-frames.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&frames -F 3 -i
&ps
```

输出示例

```text
pipeline : i/o =      3/      3  and =       0  lev =    0 (   0.00)  mem = 0.00 MB
```

## 工作原理

示例的 `i/o = 3/3` 对应三个时刻各一份输入和输出。`&ps` 只报告展开图的结构，确认哪一帧能触发 `bad` 可直接对原时序图运行 `&bmc`。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&frames [-FL <num>] [-soibavh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 要展开的时帧数 | 32 |
| `-L num` | 求复位或使能信号余因子时的扇出数限制 | 0 |
| `-s` | 切换是否禁用结构哈希 | 否 |
| `-o` | 切换是否将各帧对应的主输出相或 | 否 |
| `-i` | 切换是否初始化寄存器 | 否 |
| `-b` | 切换是否为有界模型检查生成专用 AIG | 否 |
| `-a` | 切换是否使用新算法 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L130) · [`Abc_CommandAbc9Frames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3584)

处理函数中出现的符号 · [`Gia_ManFrames2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3586) · [`Gia_ManFraSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3594) · [`Gia_ManFramesInitSpecial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3657) · [`Gia_ManUnrollAndCofactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3659) · [`Gia_ManFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3663)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
