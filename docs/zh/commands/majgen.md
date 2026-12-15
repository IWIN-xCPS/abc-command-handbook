# `majgen`

[English](../../en/commands/majgen.md)

按变量数上限枚举多数门网络。

![变量数上限 -N → 枚举多数门网络 → 可选导出函数](../figures/majgen.svg)

## 何时用

需要离线分析生成的函数时可选文件导出。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
majgen -N 5
```

## 工作原理

`-N 5` 控制枚举考虑的最大变量数。若要指定三输入多数门的精确数量，另看 `majexact` 的 `-N`。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
majgen [-N <num>] [-dvh]>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 变量数上限 | 8 |
| `-d` | 切换是否将函数写入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L80) · [`Abc_CommandMajGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2495)

处理函数中出现的符号 · [`Gem_Enumerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2497)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
