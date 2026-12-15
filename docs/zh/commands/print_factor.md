# `print_factor`

[English](../../en/commands/print_factor.md)

打印逻辑节点的因式分解式。对比展开的乘积项与提取公因子后的表达式。

![ab + ac → 提取公因子 a → a(b + c)](../figures/print_factor.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `pf`

## 快速上手

```abc
read examples/pilot.blif
print_factor
```

输出示例

```text
    ab = (ab)
   abc = (abc)
  abcd = (abcd)
…
cd_xor = (c # d)
parity = (k # cd_xor)
```

## 工作原理

例如 `ab + ac` 可写成 `a(b+c)`。提取公因子能减少表达式中的文字出现次数。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
print_factor [-snh] <node>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换为打印乘积项之和，代替因式分解式 | FF |
| `-n` | 切换真实扇入名和占位名 | real |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L101) · [`Abc_CommandPrintFactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L613)

处理函数中出现的符号 · [`Abc_NodePrintSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L615) · [`Abc_NtkPrintSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L616) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L663) · [`Abc_NodePrintFactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L672) · [`Abc_NtkPrintFactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L679)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
