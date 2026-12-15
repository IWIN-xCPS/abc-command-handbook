# `cretime`

[English](../../en/commands/cretime.md)

在带寄存器的逻辑网络上利用等价类做前向重定时，观察状态边界能推进到哪里。

![寄存器等价类 → 跨扇出分支前移 → 可能需要更多寄存器](../figures/cretime.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/flows/safe.blif
cretime
print_stats
```

输出示例

```text
interlock                     : i/o =    1/    1  lat =    3  nd =     4  edge =      7  cube =     4  lev = 2
```

## 工作原理

本例寄存器由 2 个增至 3 个。寄存器跨过分支向前移动时，多个分支可能都需要独立保存状态。

重定时沿逻辑边移动寄存器来重分配各级组合深度。移动后需要满足反馈环和初始状态约束。

## 参数

```text
cretime [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

同时检查寄存器数与最长路径。改变状态编码后要进行时序验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L115) · [`Abc_CommandCRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1626)

处理函数中出现的符号 · [`Abc_NtkCRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1631)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [术语表](../glossary.md)
