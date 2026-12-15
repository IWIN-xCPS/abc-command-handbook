# `drwsat2`

[English](../../en/commands/drwsat2.md)

先结构哈希，再交替执行 DAR 重写、因式分解与平衡，中途用低冲突预算的 `ifraig` 合并信号。

![哈希后用 DAR 优化 → 用 ifraig -C 20 合并信号 → 继续执行 DAR 优化](../figures/drwsat2.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias drwsat2` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
drwsat2
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## 工作原理

`ifraig -C 20` 把每次局部证明的冲突预算压到 20。试例最终为 19 个 AND、4 层，可据此和单独运行 `drwsat` 的 20 个 AND、7 层对照。

```text
st
drw
b -l
drw
drf
ifraig -C 20
drw
b -l
drw
drf
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L119)

[`strash`](strash.md) · [`drw`](drw.md) · [`balance`](balance.md) · [`drf`](drf.md) · [`ifraig`](ifraig.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
