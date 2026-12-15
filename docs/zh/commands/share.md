# `share`

[English](../../en/commands/share.md)

把 AIG 重组为多输入节点，转为积之和并提取共同因子，随后用 `resyn2` 整理结构。

![把 AIG 合并成多输入节点 → 转与或式并用 fx 提取子式 → 以 resyn2 整理结构](../figures/share.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias share` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
share
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## 工作原理

`fx` 在积之和表示中提取公共子式，再由 `resyn2` 整理回 AIG。最终 `and = 19` 是整条流程的结果，若只关心提取收益，应在 `fx` 两侧查看统计。

```text
st
multi -m
sop
fx
resyn2
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L120)

[`strash`](strash.md) · [`multi`](multi.md) · [`sop`](sop.md) · [`fx`](fx.md) · [`resyn2`](resyn2.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [术语表](../glossary.md)
