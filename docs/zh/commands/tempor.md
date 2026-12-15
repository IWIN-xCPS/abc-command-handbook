# `tempor`

[English](../../en/commands/tempor.md)

分离启动阶段与后续时序行为，便于分别检查初始化前缀和剩余性质。

![启动阶段行为 → 分离后续待检性质 → -c 将轨迹映回原时间轴](../figures/tempor.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
tempor -F 2
print_stats
```

输出示例

```text
Using user-given frame number (2).
No output failed in 1 frames.  Time =     0.03 sec
Reached limit on the number of timeframes (2).
interlock                     : i/o =    3/    1  lat =    3  and =     11  lev =  4
```

## 工作原理

分解后得到的反例对应新图的时间轴。将原 AIG 恢复为当前网络并保留反例后，`tempor -c` 可把轨迹换回原图的帧编号。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
tempor [-FTC <num>] [-bscvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 初始逻辑的时间帧数，0 表示使用前导长度 | 0 |
| `-T <num>` | 有界模型检查的运行时限，单位为秒，0 表示停用该限制 | 300 |
| `-C <num>` | 有界模型检查的 SAT 冲突上限，0 表示停用该限制 | 100000 |
| `-b` | 切换在初始帧上运行 BMC2 | 是 |
| `-s` | 切换使用瞬态信号 | 否 |
| `-c` | 更新在 tempor 变换后的新 AIG 上求得的当前反例 | — |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换打印三值状态空间 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L85) · [`Abc_CommandTempor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L282)

处理函数中出现的符号 · [`Abc_NtkDarTemporCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L284) · [`Abc_NtkDarTempor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L285)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
