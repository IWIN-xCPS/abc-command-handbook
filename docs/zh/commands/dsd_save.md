# `dsd_save`

[English](../../en/commands/dsd_save.md)

将当前 DSD 管理器的结构和状态写入文件，供其他会话重新载入。

![当前 DSD 结构 → 编码规模信息与状态 → 写入可复用的 DSD 文件](../figures/dsd_save.svg)

## 何时用

示例准备步骤 · [`dsd_load`](dsd_load.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
dsd_load cells.dsd
dsd_save saved.dsd
```

## 工作原理

文件头写入格式版本、变量数和 LUT 大小。程序用二进制写模式打开目标文件，若要保留旧版本应另选文件名。

不相交支持分解尝试把函数拆成依赖互不重叠的输入集合的子函数。不能继续拆分的部分可能保留为整体。

## 参数

```text
dsd_save [-bh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-b` | 切换是否处理第二个管理器 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对支持集和变量顺序。不同结构表示仍可能实现同一函数。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L150) · [`Abc_CommandDsdSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3489)

处理函数中出现的符号 · [`If_DsdManSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3525)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [术语表](../glossary.md)
