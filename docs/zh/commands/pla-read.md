# `|read`

[English](../../en/commands/pla-read.md)

将 PLA 文件读入专门的两级覆盖管理器。

![PLA 输入文件 → 解析乘积项 → 专用 PLA 工作区](../figures/pla-read.svg)

## 何时用

需要普通逻辑网络时可改用 read_pla。

## 快速上手

```abc
|read examples/lab/logic.pla
|ps
```

输出示例

```text
logic            :  In =   2  Out =   2  Cube =       3  LitIn =       6  LitOut =       4  Div =     0
```

## 工作原理

读入后用 `|ps` 可见三个立方体。想把同一文件送入普通网络流程可另用 `read_pla`。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
|read [-vh] <file_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L59) · [`Abc_CommandReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L111)

处理函数中出现的符号 · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L141) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L149) · [`Pla_ReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L150) · [`Pla_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L156)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
