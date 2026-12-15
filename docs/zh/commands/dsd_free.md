# `dsd_free`

[English](../../en/commands/dsd_free.md)

释放当前 DSD 管理器的内存。若仍需保留收集到的结构，先保存到文件。

![主、备用两个管理器 → -b 选择备用管理器 → 释放所选管理器](../figures/dsd_free.svg)

## 何时用

示例准备步骤 · [`dsd_load`](dsd_load.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
dsd_load cells.dsd
dsd_free
```

## 工作原理

主、次管理器分别释放。用 `dsd_load -b` 载入的结构要用 `dsd_free -b` 释放，普通的 `dsd_free` 操作主管理器。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd_free [-bh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换是否处理第二个管理器 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L152) · [`Abc_CommandDsdFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3639)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [术语表](../glossary.md)
