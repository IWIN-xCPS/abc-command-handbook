# `&genlutcas`

[English](../../en/commands/gia-genlutcas.md)

构造 LUT 级联综合所需的比较电路。

![目标函数 → 构造 LUT 级联模型 → 供综合使用的比较电路](../figures/gia-genlutcas.svg)

## 何时用

输入数量须超过单个 LUT 的容量，又能被整条级联覆盖。

## 快速上手

```abc
&genlutcas -N 5 -M 2 -K 3 -S 1
&ps
```

输出示例

```text
cde_ab   : i/o =     21/      1  and =      42  lev =   12 (  12.00)  mem = 0.00 MB
```

## 工作原理

两个三输入 LUT 各需 8 个真值表配置位。示例里 16 个配置位加 5 个函数输入，正好解释 `i/o = 21/1` 中的 21。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genlutcas [-NMKS num] [-P str] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 主输入数 | 0 |
| `-M num` | LUT 数量 | 2 |
| `-K num` | LUT 大小 | 6 |
| `-S num` | 随机种子 | 0 |
| `-P str` | 指定变量排列，例如 `S44` 使用 `abcd_aef` | unused |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L86) · [`Abc_CommandAbc9GenLutCas`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1869)

处理函数中出现的符号 · [`Gia_ManGenLutCas`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1871) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1953)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
