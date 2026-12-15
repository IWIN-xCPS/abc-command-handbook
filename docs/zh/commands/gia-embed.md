# `&embed`

[English](../../en/commands/gia-embed.md)

通过高维图嵌入估计节点布局，用连接关系研究哪些逻辑适合放在附近。

![节点连接关系 → 将图嵌入高维空间 → 估计相邻布局位置](../figures/gia-embed.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/adder8.blif
strash
&get
&embed -I 2 -r -v
```

输出示例

```text
Setup      =     0.00 sec
Dimensions =     0.00 sec
Matrix     =     0.00 sec
…
 2 : HPWL = 4.997870e+05  Time =     0.00 sec
Refinement =     0.00 sec
```

## 工作原理

`-r` 打开布局细化后，`-I 2` 指定两轮迭代。查看各轮的 `HPWL`，数值越小表示按包围盒半周长估计的连线总长度越短。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
&embed [-DI <num>] [-rdlscvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D num` | 图嵌入的维数 | 30 |
| `-I num` | 细化迭代次数 | 10 |
| `-r` | 切换是否进行细化 | 否 |
| `-c` | 切换是否使用聚类表示 | 否 |
| `-d` | 切换是否将布局导出到 Gnuplot 文件 | 否 |
| `-l` | 切换是否为大型布局导出 Gnuplot 文件 | 否 |
| `-s` | 切换是否在已安装 Gnuplot 时显示图像 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L89) · [`Abc_CommandAbc9Embed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1791)

处理函数中出现的符号 · [`Gia_ManSolveProblem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1860)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
