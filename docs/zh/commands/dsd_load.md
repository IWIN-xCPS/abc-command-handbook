# `dsd_load`

[English](../../en/commands/dsd_load.md)

从已有文件恢复 DSD 管理器，供结构匹配或筛选。

![打开 DSD 文件 → 清空所选管理器 → 格式有效才恢复数据](../figures/dsd_load.svg)

## 何时用

`-b` 选择第二个管理器。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
dsd_load cells.dsd
```

## 工作原理

文件能打开后，程序先清空选定的管理器，再校验文件格式。换库前可用 `dsd_save` 备份，避免格式不兼容时丢失原有内容。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd_load [-bh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换是否处理第二个管理器 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L151) · [`Abc_CommandDsdLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3558)

处理函数中出现的符号 · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3595) · [`If_DsdManLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3604)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [术语表](../glossary.md)
