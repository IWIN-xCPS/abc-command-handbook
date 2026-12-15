# `&era`

[English](../../en/commands/gia-era.md)

显式遍历小型时序图的可达状态。可在比较输出为 1 时提前停止，状态数上限能控制搜索规模。

![初始状态集 → 枚举后继状态 → 检查坏输出](../figures/gia-era.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&era -S 64 -m
```

输出示例

```text
States =         3. Reached =         5. R = 0.600. Depth =     3. Mem =    12.02 MB.  Time =     0.01 sec
Stopped after finding 5 state cubes (1 not contained) with depth 2.  Time =     0.01 sec
Output 3 of miter "pipeline" was asserted in frame 2.
The number of unique state minterms in computed state cubes is 4.   Time =     0.00 sec
Generated counter-example verified correctly.
```

## 工作原理

试例在第 2 帧触发输出，帧编号从 0 开始。末行 `Generated counter-example verified correctly` 表示已回放并确认了这条失败轨迹。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&era [-S num] [-mcdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 最大状态数（num > 0） | 1000000000 |
| `-m` | 比较电路输出为 1 时停止 | 否 |
| `-c` | 使用状态立方项代替状态最小项 | 是 |
| `-d` | 切换是否将状态转移图（STG）导出到文件 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L118) · [`Abc_CommandAbc9Era`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2833)

处理函数中出现的符号 · [`Gia_ManCollectReachable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2841) · [`Gia_ManArePerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L2842)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
