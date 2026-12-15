# `dsd_ps`

[English](../../en/commands/dsd_ps.md)

查看 DSD 管理器统计，按出现次数或支撑规模筛选值得检查的结构。

![DSD 记录 → 统计不可再分解的节点 → 统计包含这些节点的结构](../figures/dsd_ps.svg)

## 何时用

示例准备步骤 · [`dsd_load`](dsd_load.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
dsd_load cells.dsd
dsd_ps
```

## 工作原理

`ObjNDSD` 统计不能继续做不相交支撑分解的素节点，`StrNDSD` 统计至少含一个这种节点的结构。一个结构可以含多个素节点。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd_ps [-NS num] [-obvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 显示编号能被 N 整除的结构 | 0 |
| `-S num` | 显示支撑规模为 S 的结构 | 0 |
| `-o` | 切换是否打印出现次数分布 | 否 |
| `-t` | 切换是否导出真值表 | 否 |
| `-b` | 切换是否处理第二个管理器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L153) · [`Abc_CommandDsdPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3695)

处理函数中出现的符号 · [`If_DsdManPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3750)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [术语表](../glossary.md)
