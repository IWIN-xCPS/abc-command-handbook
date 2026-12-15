# `blif2aig`

[English](../../en/commands/blif2aig.md)

在已读入的网络上处理无关初值并做结构哈希，最后归一化为零初态。别名自身不读取 BLIF 文件。

![已经读入的 BLIF 网络 → 处理未知初值并结构哈希 → 零初态 AIG](../figures/blif2aig.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `fix_blif`

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias blif2aig` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/flows/bug.blif
blif2aig
print_stats
```

输出示例

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## 工作原理

示例转换后仍有 `lat = 2`，表示两个状态位都还在。需要按帧做组合分析时，可再切到 GIA 用 `&frames` 展开。

```text
undc
strash
zero
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L122)

[`undc`](undc.md) · [`strash`](strash.md) · [`zero`](zero.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
