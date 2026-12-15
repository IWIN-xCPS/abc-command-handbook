# `&polyn`

[English](../../en/commands/gia-polyn.md)

将与反图表示成代数多项式，便于检查算术逻辑的项与符号。可切换有符号解释。

![与反图与符号约定 → 进行代数展开 → 查看多项式各项](../figures/gia-polyn.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&polyn
```

输出示例

```text
HashC = 2. HashM = 3.  Total = 2. Left = 1.  Used = 1.  Time =     0.00 sec
```

## 工作原理

`-S` 的系数按 2 的幂编码。例如 `2*o0` 表示首个输出乘 4，`-0*o0` 表示该输出乘以 −1。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&polyn [-N num] [-oasvwh] [-S str]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 额外主输出的数量（-1 表示不使用） | 0 |
| `-S str` | 可选的输出签名字符串 | — |
| `-o` | 切换旧计算方法 | 否 |
| `-a` | 切换简化计算方法 | 是 |
| `-s` | 切换有符号计算 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-w` | 切换更详细的信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L78) · [`Abc_CommandAbc9Polyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L401)

处理函数中出现的符号 · [`Gia_PolynBuild2Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L403) · [`Abc_CommandAbc9Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L454) · [`Gia_PolynReorder`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L464) · [`Gia_PolynBuild`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcArith.c#L465)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
