# `&maxi`

[English](../../en/commands/gia-maxi.md)

沿用当前寄存器初态分类做进一步的多帧实验，用新结果替换原分类。

![已保存的初态分类 → 跨多个时帧扩展 → 更新寄存器分类](../figures/gia-maxi.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&inse`](gia-inse.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&inse -F 3 -W 1
&maxi -F 3 -W 1
```

输出示例

```text
After 3 frames, found a sequence to produce 0 x-values (out of 2).  Total runtime =     0.00 sec
The problem is SAT after 0 iterations.  Total runtime =     0.03 sec
```

## 工作原理

`-F` 和 `-T` 的值会传到实际计算函数。本版虽接受 `-W` 和 `-s`，却没有在这一步用到它们。

寄存器输出提供当前状态，寄存器输入定义下一状态。组合部分相同的两个网络仍可能因初值而产生不同轨迹。

## 参数

```text
&maxi [-FWT num] [-svh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时间帧数 | 5 |
| `-W num` | 接收仿真字数，但本版 `Gia_ManMaxiTest` 不使用此值 | 1000 |
| `-T num` | 全局近似运行时限（秒） | 0 |
| `-s` | 切换三值仿真标记，但本版后端未使用该标记 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分主端口和寄存器边界，保留状态对应关系，并按时序语义复核变换。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L122) · [`Abc_CommandAbc9Maxi`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3367)

处理函数中出现的符号 · [`Gia_ManMaxiTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3369)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&inse`](gia-inse.md) · [术语表](../glossary.md)
