# `putontop`

[English](../../en/commands/putontop.md)

将文件中组合网络的输入接到当前组合网络的输出，形成级联。先检查中间接口是否相容。

![当前网络的输出 → 接到文件中网络的输入 → 级联网络](../figures/putontop.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read lower.blif
putontop upper.blif
```

## 工作原理

下层若有三个输出，上层就必须有三个输入。任一侧包含寄存器也会在级联之前被拒绝。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
putontop [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | **不生效**。不会改变组合逻辑处理方式。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L122) · [`Abc_CommandPutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1034)

处理函数中出现的符号 · [`Abc_NtkPutOnTop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1036) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1062) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1067)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
