# `print_mffc`

[English](../../en/commands/print_mffc.md)

逐节点查看最大无扇出锥的统计，估算替换某个根后可能释放多少逻辑。

![从 n14 开始 → 遇到主输入就停止 → 锥中只有一个节点 · pilot 的第一个与门上游只有主输入，因此它的锥只含自身。对更大的锥，遇到外部仍需使用的节点就要停止回溯。](../figures/print_mffc.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
print_mffc
```

输出示例

```text
Node =    n14 : Supp =   2  Cone =   1  ( n14 )
Node =    n20 : Supp =   7  Cone =   6  ( n15 n16 n17 n18 n19 n20 )
Node =    n27 : Supp =   6  Cone =   7  ( n21 n22 n25 n23 n24 n26 n27 )
Node =    n30 : Supp =   2  Cone =   3  ( n28 n29 n30 )
Node =    n33 : Supp =   3  Cone =   6  ( n28 n29 n30 n31 n32 n33 )
```

## 工作原理

从根向输入追踪，遇到仍被锥外逻辑使用的节点就止步。分别看 `Supp` 边界和 `Cone` 规模。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_mffc [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L99) · [`Abc_CommandPrintMffc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L566)

处理函数中出现的符号 · [`Abc_NtkPrintMffc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L570)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
