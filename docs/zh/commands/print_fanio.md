# `print_fanio`

[English](../../en/commands/print_fanio.md)

统计节点的扇入和扇出分布，找出输入过宽或被大量复用的信号。

![ab 有两个输入和三个用户 → 按扇入数统计节点个数 → 按扇出数统计节点个数 · 条形长度表示节点个数。pilot 有 13 个节点的扇入数为 2，只有一个节点的扇出数为 3。](../figures/print_fanio.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `pfan`

## 快速上手

```abc
read examples/pilot.blif
print_fanio
```

输出示例

```text
The distribution of fanins and fanouts in the network:
         Number   Nodes with fanin  Nodes with fanout
              1 :                             13
              2 :           13
              3 :            1                 1
Fanins: Max = 3. Ave = 2.07.  Fanouts: Max = 3. Ave =  1.14.
```

## 工作原理

扇入对应节点直接依赖的信号，扇出对应直接使用它的对象。看分布尾部可定位极端值。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_fanio [-fiscmvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 切换统计所有节点的扇入和扇出 | 否 |
| `-i` | 切换统计组合输入及组合输出的扇入和扇出 | 否 |
| `-s` | 切换统计组合输入的传递扇出与组合输出的传递扇入支持集大小 | 否 |
| `-c` | 切换统计组合输入的传递扇出锥和组合输出的传递扇入锥规模 | 否 |
| `-m` | 切换为打印最大无扇出锥大小，代替扇出数 | 否 |
| `-v` | 切换详细统计格式 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L98) · [`Abc_CommandPrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L486)

处理函数中出现的符号 · [`Abc_NtkPrintFanioNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L532) · [`Abc_NtkPrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L536)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [术语表](../glossary.md)
