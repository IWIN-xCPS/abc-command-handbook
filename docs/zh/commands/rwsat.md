# `rwsat`

[English](../../en/commands/rwsat.md)

先做结构哈希，再放宽层级要求执行重写、平衡、重写与因式分解，为 SAT 准备较紧凑的图。

![结构哈希与重写 → 平衡后再次重写 → 在求解前重新提取因子 · 脚本以因式分解结束。还需对优化后的比较电路另行执行 sat，才能获得判定。](../figures/rwsat.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias rwsat` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
rwsat
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     19  lev =  4
```

## 工作原理

示例完成时得到 19 个 AND、4 层。脚本止于因式分解，若输入是差异比较电路，接下来可用 `sat` 判断差异是否能被触发。

```text
st
rw -l
b -l
rw -l
rf -l
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L118)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`refactor`](refactor.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
