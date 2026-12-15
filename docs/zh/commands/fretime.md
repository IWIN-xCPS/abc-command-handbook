# `fretime`

[English](../../en/commands/fretime.md)

利用网络流寻找减少寄存器数量的重定时方案。带等价选择的图需要先消除选择节点。

![无备选结构的 AIG → 用网络流优化边界 → 尝试减少寄存器](../figures/fretime.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `fr`

## 快速上手

```abc
read examples/flows/safe.blif
strash
fretime
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## 工作原理

前向限制 `-f` 和后向限制 `-b` 互斥。若规定寄存器移动方向，注意不要同时打开二者。

重定时沿逻辑边移动寄存器来重分配各级组合深度。移动后需要满足反馈环和初始状态约束。

## 参数

```text
fretime [-M num] [-D num] [-fbvih]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M num` | 最大迭代次数 | 999 |
| `-D num` | 允许的最大时延 | 无 |
| `-f` | 仅允许前向重定时 | 否 |
| `-c` | 使用快速但较保守的时延约束 | 否 |
| `-g` | 保证计算初态 | 否 |
| `-b` | 仅允许后向重定时 | 否 |
| `-k` | 禁止跨常量节点重定时 | 否 |
| `-i` | 启用初态计算 | 是 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

同时检查寄存器数与最长路径。改变状态编码后要进行时序验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L114) · [`Abc_CommandFlowRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1476)

处理函数中出现的符号 · [`Abc_FlowRetime_MinReg`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1487) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1582)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
