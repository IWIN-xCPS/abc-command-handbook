# `read_formula`

[English](../../en/commands/read_formula.md)

按 DSD 表达式语法创建逻辑网络。星号表示与，加号在这里表示异或。

![DSD 表达式 → * 表示与，+ 表示异或 → 表达式网络](../figures/read_formula.svg)

## 何时用

只有一个布尔表达式时，可以直接从公式开始。

## 快速上手

```abc
read_formula a*b
print_stats
```

输出示例

```text
dsd                           : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## 工作原理

示例表达式经过 DSD 读取路径，最终只有一个双输入节点。可用 `print_factor` 查看其函数。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
read_formula [-h] <formula>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 源码 · 切换 `fCheck`，未见后续使用 | — |
| `-h` | 显示命令摘要 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L130) · [`IoCommandReadDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1045)

处理函数中出现的符号 · [`Io_ReadDsd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1051)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
