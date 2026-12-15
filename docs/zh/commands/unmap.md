# `unmap`

[English](../../en/commands/unmap.md)

解除当前网络的标准单元绑定，用与或式（SOP）保存各门的逻辑功能。

![已映射的门 → 解除门库绑定 → SOP 节点函数 · 映射后的 pilot 电路仍有 13 个节点和 28 条边。报告改为统计 16 个乘积项，不再列出面积和延迟。](../figures/unmap.svg)

## 何时用

用 [`map`](map.md) 得到了门级网络，希望检查各节点的逻辑或改映射到 FPGA 时用。先记录原有面积、延迟和门型清单。

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
unmap
print_stats
```

两行都是 13 个节点、28 条边、4 层。第二行的 `cube = 16` 是各节点与或式的乘积项总数，原先的面积和延迟字段消失。

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
unmap
strash
if -K 4
print_stats
```

解除绑定后做 [`strash`](strash.md)，再用 [`if`](if.md) 重新划分逻辑。本例得到 7 个节点、3 层。

## 工作原理

ABC 在原网络上逐个访问门，从库中取出函数的与或式，核对变量数和节点扇入数，将该表达式复制进网络自己的存储区。原有连接保留。例如 `XOR2` 变成 `¬A·B + A·¬B`，仍占一个节点，贡献两个乘积项。

## 参数

`unmap [-h]`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-h` | — | 显示帮助。无参数时执行转换。 |

## 易错点

- 入口检查当前网络是否绑定标准单元。普通 AIG、`if` 的 LUT 逻辑和已经解除绑定的网络都不适用。
- 该命令保留映射选出的门边界。要回到映射前的网络，请重新读入原文件。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L83) · [`Abc_CommandUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1363-L1404)
- [`Abc_NtkMapToSopUsingLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcFunc.c#L1194-L1232) 读取门函数并逐节点注册 SOP。
