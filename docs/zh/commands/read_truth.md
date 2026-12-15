# `read_truth`

[English](../../en/commands/read_truth.md)

用真值表构造节点。十六进制 8 的四个位为 1000，表示两输入与。

![十六进制数 8 → 从第 3 位读到第 0 位 → 二输入与门 · 最右位对应输入 00。只有编号 3 对应的输入 11 取值为 1。](../figures/read_truth.svg)

## 何时用

只知道一个小函数的真值表时，可以直接建电路，省去编写网表的步骤。

别名与简写 · `rt`

## 快速上手

```abc
read_truth 8
print_stats
```

输出示例

```text
ex                            : i/o =    2/    1  lat =    0  nd =     1  edge =      2  cube =     1  lev = 1
```

## 工作原理

按低位对应全零输入的约定，`8` 只有最高位为 1，恰好编码两输入与。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
read_truth [-xfh] <truth> <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-x` | 在二进制与十六进制表示之间切换 | hex |
| `-f` | 切换从文件读取真值表 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L137) · [`IoCommandReadTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1485)

处理函数中出现的符号 · [`Extra_FileReadContents`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1525) · [`Abc_SopFromTruthsHex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1532) · [`Abc_SopFromTruthsBin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1534) · [`Abc_NtkCreateWithNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1544)

[`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
