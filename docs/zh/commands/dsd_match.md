# `dsd_match`

[English](../../en/commands/dsd_match.md)

检查库中的 DSD 结构能否匹配目标单元。可为每个检查设置冲突预算。

![已存 DSD 结构 → 检查与目标单元的匹配 → 必要时用 SAT 检查](../figures/dsd_match.svg)

## 何时用

示例准备步骤 · [`dsd_load`](dsd_load.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
dsd_load cells.dsd
dsd_match -K 4
```

## 工作原理

用 `-K 4` 时，支撑不超过四个变量的函数已能放进单个 LUT，程序跳过它们。更大的函数先做结构检查，必要时再用 SAT 检查能否分解。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd_match [-KCPI num] [-fasvh] [-S str]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 调优使用的 LUT 大小 | 0 |
| `-C num` | 最大冲突次数 | 10000 |
| `-P num` | 最大进程数 | 1 |
| `-I num` | 支撑规模小于此值时跳过检查 | 0 |
| `-S str` | 描述可编程单元的字符串 | not used |
| `-f` | 切换是否使用快速检查 | 否 |
| `-a` | 切换是否把本次调优结果追加到现有结果 | 否 |
| `-s` | 切换是否使用专用检查 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L154) · [`Abc_CommandDsdMatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3787)

处理函数中出现的符号 · [`If_DsdManGetCellStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3869) · [`Id_DsdManTuneStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3875) · [`If_DsdManTune`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3878)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [术语表](../glossary.md)
