# `recadd3`

[English](../../en/commands/recadd3.md)

依次在结构哈希、平衡、压缩与映射等阶段收集子图。脚本要求提前启动 `rec_start3`。

![已启动的记录器 → 在六处综合步骤采样 → 积累 LMS 备选结构](../figures/recadd3.svg)

## 何时用

示例准备步骤 · [`rec_start3`](rec_start3.md) → [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias recadd3` 查看它依次执行哪些命令。

## 快速上手

```abc
rec_start3 -K 6
read examples/pilot.blif
recadd3
rec_ps3
rec_stop3
```

输出示例

```text
File name is not given on the command line. Starting a new record.
Library with 6 vars has 60 classes and 127 AIG subgraphs with 288 AND nodes.
Subgraphs tried                             =        701. (100.00 %)
…
Runtime: Other  =     0.00 sec ( 75.00 %)
Runtime: TOTAL  =     0.00 sec (100.00 %)
```

## 工作原理

脚本在六处调用 `rec_add3`，示例共尝试 701 个子图，留下 127 个，覆盖 60 类函数。相同电路仅在初次结构哈希后采集时覆盖 23 类。

```text
st
rec_add3
b
rec_add3
dc2
rec_add3
if -K 8
bidec
st
rec_add3
dc2
rec_add3
if -g -K 6
st
rec_add3
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L148)

[`strash`](strash.md) · [`rec_add3`](rec_add3.md) · [`balance`](balance.md) · [`dc2`](dc2.md) · [`if`](if.md) · [`bidec`](bidec.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`rec_start3`](rec_start3.md) · [`read`](read.md) · [术语表](../glossary.md)
