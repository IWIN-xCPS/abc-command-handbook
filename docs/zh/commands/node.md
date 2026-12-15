# `node`

[English](../../en/commands/node.md)

只提取指定节点的局部函数，以其直接扇入为接口。若要保留上游逻辑，应使用 `cone`。

![指定节点 → 在直接扇入处切开 → 独立的局部函数](../figures/node.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
node parity
print_stats
```

输出示例

```text
parity                        : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     2  lev = 1
```

## 工作原理

`parity` 的两个直接输入是 `k` 和 `cd_xor`。尽管原始奇校验依赖三位，提取出的节点只有两个输入。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
node [-h] <name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L128) · [`Abc_CommandNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1677)

处理函数中出现的符号 · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1715) · [`Abc_NtkCreateFromNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1722)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
