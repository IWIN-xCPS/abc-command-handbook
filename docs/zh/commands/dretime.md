# `dretime`

[English](../../en/commands/dretime.md)

移动时序 AIG 中的寄存器边界，尝试减少寄存器或向前推动寄存器。变换后核对初始行为。

![时序 AIG → 移动寄存器边界 → 复核初始行为](../figures/dretime.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `dret`

## 快速上手

```abc
read examples/flows/safe.blif
strash
dretime
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## 工作原理

本例处理后仍为两个寄存器、三个与节点。需要判断重定时是否改变边界时，可比较各寄存器的驱动逻辑。

重定时沿逻辑边移动寄存器来重分配各级组合深度。移动后需要满足反馈环和初始状态约束。

## 参数

```text
dretime [-NS num] [-mfbiavh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 单帧迭代次数上限 | 20 |
| `-S num` | 前向重定时步数上限 | 100000 |
| `-m` | 切换最小面积重定时与最大前移重定时 | min-area |
| `-f` | 仅允许前向重定时 | 否 |
| `-b` | 仅允许后向重定时 | 否 |
| `-i` | 启用初态计算 | 是 |
| `-a` | 启用快速最大前移算法 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

同时检查寄存器数与最长路径。改变状态编码后要进行时序验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L113) · [`Abc_CommandDRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1337)

处理函数中出现的符号 · [`Abc_NtkDarRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1348) · [`Abc_NtkDarRetimeF`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1349) · [`Abc_NtkDarRetimeMinArea`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1350) · [`Abc_NtkDarRetimeMostFwd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1351)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
