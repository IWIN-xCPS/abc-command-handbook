# `dsd_filter`

[English](../../en/commands/dsd_filter.md)

清理或筛选已加载 DSD 管理器中的匹配标记。在换用不同目标单元前先清除旧匹配。

![已存 DSD 条目 → -m 清除匹配标记 → 准备匹配新的目标单元](../figures/dsd_filter.svg)

## 何时用

示例准备步骤 · [`dsd_load`](dsd_load.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
dsd_load cells.dsd
dsd_filter -m
```

## 工作原理

`-m` 清除已有匹配标记，`-o` 清零出现次数。若还要按出现频率用 `-L` 过滤，先保留计数。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd_filter [-LK num] [-omiutsvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 移除出现次数低于此值的结构 | 0 |
| `-K num` | 为 DSD 管理器设置的新 LUT 大小 | -1 |
| `-o` | 切换是否清零出现次数 | 否 |
| `-m` | 切换是否清除匹配标记 | 否 |
| `-i` | 切换是否反转匹配标记 | 否 |
| `-u` | 切换是否标记单极性函数（unate） | 否 |
| `-t` | 切换是否标记阈值函数 | 否 |
| `-s` | 切换是否用启发式方法标记阈值函数 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L156) · [`Abc_CommandDsdFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3979)

处理函数中出现的符号 · [`If_DsdManFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4039) · [`If_DsdManSetLutSize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4041) · [`If_DsdManCleanOccur`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4043) · [`If_DsdManCleanMarks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4045) · [`If_DsdManInvertMarks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4047)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [术语表](../glossary.md)
