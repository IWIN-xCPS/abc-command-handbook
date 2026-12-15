# `&genprefix`

[English](../../en/commands/gia-genprefix.md)

搜索较浅的前缀加法器。

![加法器各位 → 搜索前缀结构 → 浅层进位逻辑 · 额外的进位位保留两个八位无符号数相加的完整结果。](../figures/gia-genprefix.svg)

## 何时用

位宽固定时可改变扇出上限，观察深度与共享的取舍。

## 快速上手

```abc
&genprefix -N 8 -I 2
&ps
```

输出示例

```text
i/o =     16/      9  and =      81  lev =   10 (   7.33)  mem = 0.00 MB
```

## 工作原理

两个 8 位无符号数相加最多得到 510，需要 9 位表示。示例的 `i/o = 16/9` 因此多保留了一位进位。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
&genprefix [-NFSIR <num>] [-dmov]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 加法器位宽 | 8 |
| `-F num` | 扇出数上限 | 4 |
| `-S num` | 随机化搜索使用的种子 | 0 |
| `-I num` | 寻找最小前缀树的迭代次数 | 1 |
| `-R num` | 延迟放宽量（相对 log2(N) 最多允许增加的层数） | 0 |
| `-d` | 切换是否以 Verilog 导出加法器 | 否 |
| `-m` | 切换是否以 Verilog 导出比较电路 | 否 |
| `-o` | 切换是否进行额外优化 | 否 |
| `-v` | 切换详细信息输出 | 否 |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L86) · [`Abc_CommandAbc9GenPrefix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L985)

处理函数中出现的符号 · [`Gia_ManDupFromArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L987)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
