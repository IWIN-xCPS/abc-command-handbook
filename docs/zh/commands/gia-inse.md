# `&inse`

[English](../../en/commands/gia-inse.md)

从全零初态出发试验寄存器初态分类。重新运行会丢弃先前保存的分类。

![全零初始状态 → 对寄存器初态分类 → 替换已保存的分类](../figures/gia-inse.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&inse -F 3 -W 1
```

输出示例

```text
After 3 frames, found a sequence to produce 0 x-values (out of 2).  Total runtime =     0.00 sec
```

## 工作原理

`-F` 和 `-W` 分别控制展开帧数和仿真字数。本版入口虽解析 `-T` 和 `-s`，却没有把这两个值传到实际计算函数。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&inse [-FWT num] [-svh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时间帧数 | 10 |
| `-W num` | 机器字数 | 1000 |
| `-T num` | 接收秒数，但本版 `Gia_ManInseTest` 没有将其传给实际计算函数 | 0 |
| `-s` | 切换三值仿真标记，但本版后端未使用该标记 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L121) · [`Abc_CommandAbc9Inse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3272)

处理函数中出现的符号 · [`Gia_ManInseTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3274)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
