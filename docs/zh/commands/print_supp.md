# `print_supp`

[English](../../en/commands/print_supp.md)

查看每个组合输出依赖的输入集合。区分图上可达的输入与真正能改变函数值的输入。

![从各输出出发 → 沿路径追溯到输入 → 统计不同输入的数量 · 结构支撑集对每个可达输入只计一次。虽然 mux 的两个分支都用了 ab，a 和 b 仍各计一次。](../figures/print_supp.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `psu`

## 快速上手

```abc
read examples/pilot.blif
strash
print_supp
```

输出示例

```text
Structural support info:
    0                 match :  Cone =     7.  Supp =     8. (PIs =     8. FFs =     0.)
    1                   mux :  Cone =     8.  Supp =     7. (PIs =     7. FFs =     0.)
    2                parity :  Cone =     6.  Supp =     3. (PIs =     3. FFs =     0.)
```

## 工作原理

结构支持集只问有没有路径，功能支持集还要确认翻转该变量能否改变输出。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
print_supp [-svwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换仅打印结构支持集 | 是 |
| `-v` | 启用详细输出 | 否 |
| `-w` | 打印组合输入与组合输出的依赖矩阵 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L104) · [`Abc_CommandPrintSupport`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L798)

处理函数中出现的符号 · [`Sim_ComputeFunSupp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L806) · [`Abc_NtkPrintStrSupports`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L807)

[`print_io`](print_io.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
