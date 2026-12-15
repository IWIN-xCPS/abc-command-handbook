# `pathenum`

[English](../../en/commands/pathenum.md)

枚举方格上不重复访问顶点的路径。

![方格图 → 每个顶点至多访问一次 → 统计不重复访问顶点的路径 · 沿高亮路径从一个角走到对角，每个顶点只访问一次。其他较短的合法路径也计入总数。](../figures/pathenum.svg)

## 何时用

先用小网格观察规模增长对枚举成本的影响。

## 快速上手

```abc
pathenum -N 3
```

生成文件 · `grid_3x3_e012.aig`

输出示例

```text
States =       62   Paths =                       12  Time =     0.00 sec
Finished dumping AIG into file "grid_3x3_e012.aig".
```

## 工作原理

`States = 62` 统计搜索状态，`Paths = 12` 才是路径数。示例还导出了 `grid_3x3_e012.aig`。

生成器用尺寸或结构参数构造测试对象。固定输入参数有助于把后续算法的差异与样本变化分开。

## 参数

```text
pathenum [-N num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 网格大小 | 4 |
| `-z` | **不生效**。不会选择 ZDD 算法。 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先用小规模参数，确认输出是内存对象还是磁盘文件，并检查覆盖风险。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L82) · [`Abc_CommandPathEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1448)

处理函数中出现的符号 · [`Abc_EnumerateFrontierTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1450)

[`read`](read.md) · [`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
