# `sim3`

[English](../../en/commands/sim3.md)

随机仿真时序 miter，可指定种子重复实验。多输出模式下能继续寻找其他输出的反例。

![按指定种子仿真 → 优先探索罕见寄存器组合 → 继续搜索更多失败轨迹](../figures/sim3.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
sim3 -F 4 -N 3
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2.  Time =     0.00 sec
```

## 工作原理

仿真将寄存器分组，借助罕见的状态组合来选择后续仿真的起点。`-B` 指定每组的寄存器数，`-N` 设置随机种子。

仿真把输入模式通过逻辑传播并采样输出。按位并行可在一次机器字运算中处理多个模式。

## 参数

```text
sim3 [-FWBRSNTG num] [-L file] [-advzh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 仿真的时帧数 | 20 |
| `-W num` | 仿真使用的字数 | 50 |
| `-B num` | 每个分组的触发器数量 | 8 |
| `-R num` | 仿真轮数 | 0 |
| `-S num` | 重启前的轮数 | 0 |
| `-N num` | 随机种子（1 ≤ num ≤ 1000） | 0 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-G num` | 距上次找到反例的近似时间间隔上限（秒） | 0 |
| `-L file` | 日志文件名 | no logging |
| `-a` | 切换是否在找到一个可满足的输出后继续求解其余输出 | 否 |
| `-d` | 切换是否将已找到满足赋值的输出置为 0 | 否 |
| `-i` | 切换将初态改成最后一个稀有状态 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-z` | 切换是否隐藏已求解输出的报告 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

记录模式数、随机种子和帧数。有限样本中没有观察到差异，仍需正式验证。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L96) · [`Abc_CommandSim3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L513)

处理函数中出现的符号 · [`Abc_NtkDarSeqSim3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L515) · [`Ssw_RarSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L521) · [`Abc_LatchSetInit1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L671) · [`Abc_NtkRestrashZero`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L673) · [`Abc_NtkDropSatOutputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L690)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
