# `&muxprep`

[English](../../en/commands/gia-muxprep.md)

在不增加与反图深度的前提下整理译码选择树、优先级链和比较逻辑，为后续映射准备结构。

![译码器与选择链 → 在原深度内调整结构 → 准备映射候选](../figures/gia-muxprep.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&muxprep -v
&ps
```

输出示例

```text
&muxprep: decoded   groups = 0  trees = 0  skipped = 0  ANDs = 20 -> 20  skipped
&muxprep: priority  groups = 0  trees = 0  skipped = 0  ANDs = 20 -> 20  skipped
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

示例日志里 `priority groups = 0` 表示没有找到可处理的优先级组。该阶段跳过重建，所以前后都是 20 个与节点。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&muxprep [-KWG <num>] [-d | -p | -wtc] [-r | -l] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 最大地址变量数（1 至 20） | 20 |
| `-W <num>` | 共享优先级控制的最少通道数 | 8 |
| `-G <num>` | 译码所需的与节点数最小降幅，以百分比计（0 至 100） | 2 |
| `-d` | 只尝试译码型多路器树 | — |
| `-p` | 只尝试优先级链 | — |
| `-w` | 切换共享控制信号不超过 10 个的数据窗口 | 是 |
| `-t` | 切换额外的优先级链优化轮次 | 是 |
| `-c` | 切换比较逻辑重写 | 是 |
| `-r` | 只尝试逐位串行比较 | — |
| `-l` | 只尝试平衡树比较 | — |
| `-v` | 切换打印变换统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L153) · [`Abc_CommandAbc9MuxPrep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3354)

处理函数中出现的符号 · [`Gia_ManMuxPrep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3400)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
