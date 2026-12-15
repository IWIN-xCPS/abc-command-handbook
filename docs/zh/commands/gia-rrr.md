# `&rrr`

[English](../../en/commands/gia-rrr.md)

组合冗余消除与重代入，并可将搜索拆为多个分区或重启任务。

![划分搜索任务 → 消除冗余逻辑 → 重代入已有信号](../figures/gia-rrr.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&rrr -T 2
&ps
```

输出示例

```text
i/o =     10/      3  and =      20  lev =    6 (   4.67)  mem = 0.00 MB
```

## 工作原理

示例从 7 层降至 6 层，仍有 20 个与节点。默认 `-X 0` 使用单次添加的重代入策略，可与 `-X 1` 允许多次添加的结果对照。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&rrr [-XYZNJKLBDRWTCGVPOAQS num] [-abdegh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-X num` | 优化方法 | 0 |
| `-Y num` | 优化流程 | 0 |
| `-Z num` | 分区方式 | 0 |
| `-N num` | 通过重启或分区创建的任务数 | 1 |
| `-J num` | 线程数 | 1 |
| `-K num` | 最大分区大小（0 表示不分区） | 0 |
| `-L num` | 最小分区大小 | 0 |
| `-B num` | 最大并行分区数 | 1 |
| `-D num` | 节点与新增扇入间的最大距离（0 表示不限） | 0 |
| `-R num` | 随机数生成器种子 | 0 |
| `-W num` | 仿真字数 | 10 |
| `-T num` | 超时时间，以秒计（0 表示不限） | 0 |
| `-C num` | 冲突数上限（0 表示不限） | 0 |
| `-G num` | 扇入代价函数（-1 表示随机） | -1 |
| `-V num` | 调度器输出详细程度 | 0 |
| `-P num` | 分区器输出详细程度 | 0 |
| `-O num` | 优化器输出详细程度 | 0 |
| `-A num` | 分析器输出详细程度 | 0 |
| `-Q num` | 仿真器输出详细程度 | 0 |
| `-S num` | SAT 求解器输出详细程度 | 0 |
| `-a` | 使用基于 BDD 的 CSPF 分析器 | 否 |
| `-b` | 使用基于 BDD 的 MSPF 分析器 | 否 |
| `-d` | 确保执行结果可复现 | 是 |
| `-e` | 导入分区改动后依次执行 c2rs 和 dc2 | 否 |
| `-g` | 舍弃增加代价的改动 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L145) · [`Abc_CommandAbc9Rrr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3947)

处理函数中出现的符号 · [`Gia_ManRrr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4115)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
