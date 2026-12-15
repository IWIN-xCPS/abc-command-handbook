# `cascade`

[English](../../en/commands/cascade.md)

尝试用一串相连的查找表实现输出函数。

![输出 BDD → 尝试构造 LUT 链 → 返回原 AIG 的副本 · 后端尝试级联分解，返回的却是原 AIG 的副本。继续使用前应核对返回网络。](../figures/cascade.svg)

## 何时用

想试试相近的操作，可以看 [`lutcasdec2`](lutcasdec2.md)。

## 快速上手

这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。

## 工作原理

后端先建全局 BDD，再调用级联分解实验。此版返回的是传给实验的 AIG 的副本，因此不能仅凭后续 `print_stats` 判断级联用了几个 LUT。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | 每个 LUT 的输入数 | 12 |
| `-c` | 综合后检查等价性 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L97) · [`Abc_CommandCascade`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L697)

处理函数中出现的符号 · [`Abc_NtkCascade`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L703) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L756)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
