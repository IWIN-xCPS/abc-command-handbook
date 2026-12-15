# `|gen`

[English](../../en/commands/pla-gen.md)

生成随机或专用的乘积项覆盖表，在 PLA 工作区观察乘积项数和文字数。

![三个输入变量 → 生成三个完整乘积项 → 共九个输入文字](../figures/pla-gen.svg)

## 何时用

没有现成的 PLA 文件时，可以先生成一组小样本练习。

## 快速上手

```abc
|gen -I 3 -O 1 -P 3
|ps
```

输出示例

```text
rand_3_1_3       :  In =   3  Out =   1  Cube =       3  LitIn =       9  LitOut =       3  Div =     0
```

## 工作原理

本例生成三输入单输出的三个立方体，输入文字总数为 9。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
|gen [-IOPS num] [-spvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 输入数 | 8 |
| `-O num` | 输出数 | 1 |
| `-P num` | 乘积项数 | 20 |
| `-S num` | 随机种子，取 0 到 1000 | 0 |
| `-s` | 切换以 PLA 文件生成排序器 | 否 |
| `-p` | 切换生成素数检测器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L62) · [`Abc_CommandGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L291)

处理函数中出现的符号 · [`Pla_GenSorter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L293) · [`Pla_ManPrimesDetector`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L369) · [`Gia_ManRandom`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L372) · [`Pla_ManGenerate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L375) · [`Pla_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L377)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
