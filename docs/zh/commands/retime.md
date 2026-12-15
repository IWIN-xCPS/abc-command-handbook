# `retime`

[English](../../en/commands/retime.md)

按选定模式移动寄存器以优化时延或寄存器数量。重定时后需要核对逐拍行为。

![寄存器位于 f 和 g 之间 → 向前跨过逻辑 g → 寄存器移到 g 之后 · Q 表示寄存器。跨过 g 后，寄存器两侧的组合延迟重新分配。要为新位置选择保持初始行为的初值。](../figures/retime.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `r3 = retime -M 3` · `r3b = retime -M 3 -b` · `r3f = retime -M 3 -f` · `ret`

## 快速上手

```abc
read examples/flows/safe.blif
strash
retime -M 5
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  nd =     3  edge =      6  cube =     3  lev = 1
```

## 工作原理

示例的模式 5 先运行模式 3 的面积优化，再运行模式 4 的时延优化。最终仍有两个寄存器。

重定时沿逻辑边移动寄存器来重分配各级组合深度。移动后需要满足反馈环和初始状态约束。

## 参数

```text
retime [-MD num] [-fbsovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M num` | 选用的重定时算法 | 5 |
| `-D num` | 最小时延目标，0 表示不启用 | 0 |
| `-f` | 在模式 3、4、5 下只允许前向重定时 | 否 |
| `-b` | 在模式 3、4、5 下只允许后向重定时 | 否 |
| `-s` | 在模式 4 下只执行一步重定时 | 否 |
| `-o` | 使用旧版寄存器命名规则 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

同时检查寄存器数与最长路径。改变状态编码后要进行时序验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L112) · [`Abc_CommandRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1174)

处理函数中出现的符号 · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1271) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1277) · [`Abc_NtkRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1279) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1286)

[`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
