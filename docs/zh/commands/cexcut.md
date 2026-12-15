# `cexcut`

[English](../../en/commands/cexcut.md)

从当前反例的选定帧提取坏状态逻辑，生成可继续分析的新网络。

![bug.blif 的失败轨迹 → 选取第 0 至 2 帧 → 提取坏状态逻辑 · 截取区间包含首尾两帧。返回的是描述坏状态的网络，可用 print_stats 检查其规模。](../figures/cexcut.svg)

## 何时用

本例先用有界模型检查寻找反例。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 3
cexcut -F 0 -G 2
print_stats
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

`-F 0 -G 2` 覆盖初态到出错帧。本例新网络有两个寄存器，若只想得到组合条件，可查看 `-c`。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
cexcut [-FG num] [-cnmvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 从 0 开始编号的起始帧 | 0 |
| `-G num` | 从 0 开始编号的结束帧 | 1000000000 |
| `-c` | 切换是否输出各变量均为单极性的组合电路 | 否 |
| `-n` | 切换是否只生成一个坏状态 | 否 |
| `-m` | 切换是否为 G 之后的所有帧生成坏状态 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L100) · [`Abc_CommandCexCut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L930)

处理函数中出现的符号 · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1005) · [`Bmc_AigTargetStates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1006) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1007) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1013)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [术语表](../glossary.md)
