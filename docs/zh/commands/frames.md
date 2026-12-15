# `frames`

[English](../../en/commands/frames.md)

把连续多拍的寄存器转移展开成组合逻辑。指定 `-i` 固定初态，便于分析复位后的行为。

![复制状态转移逻辑 → 用 -i 从零初态开始 → 读出三帧的输出 · 每一帧有独立的 en。到第 2 帧 q 保存 en₁，r 保存 en₀，因此更新两次后 bad 才可能为 1。](../figures/frames.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
frames -F 3 -i
print_stats
```

输出示例

```text
pipeline_3_frames             : i/o =    3/    3  lat =    0  and =      1  lev =  1
```

## 工作原理

展开三帧后每一拍都拥有独立的 `en`。首两帧输出恒为 0，第三帧只需计算前两拍输入的与，因此图中只剩一个与节点。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
frames [-F <num>] [-ivh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 要展开的时帧数 | 5 |
| `-i` | 切换是否初始化第一帧 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L103) · [`Abc_CommandFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L217)

处理函数中出现的符号 · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L268) · [`Abc_NtkFrames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L269)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
