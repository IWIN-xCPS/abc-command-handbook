# `match`

[English](../../en/commands/match.md)

通过仿真寻找两个时序电路的结构对应与差异区域，适合在正式等价验证前定位变化。

![两个时序设计 → 用仿真寻找对应关系 → 定位变化区域](../figures/match.svg)

## 何时用

两个时序设计只改了一小块时，先找出可能变化的区域，再集中验证。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
match original.aig optimized.aig
```

## 工作原理

`-D` 控制从已发现的差异向外延伸多远。先看原始差异，再扩大范围以检查相邻逻辑。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
match [-D num] [-mv] <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D num` | 扩展差异区域的距离 | 0 |
| `-m` | 切换单个差异电路与两个网络的输入方式 | two networks |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L109) · [`Abc_CommandMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1236)

处理函数中出现的符号 · [`Abc_NtkDarMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1246) · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1299)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
