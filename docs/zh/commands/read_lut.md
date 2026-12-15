# `read_lut`

[English](../../en/commands/read_lut.md)

把一份或多份 LUT 库装入按顺序编号的槽位，替换原有模型。用 `print_lut` 核对当前库。

![LUT 库文件 → 按顺序装入库槽位 → 用 print_lut 检查](../figures/read_lut.svg)

## 何时用

目标器件上的查找表尺寸或延时不同时，用库文件告诉映射器有哪些选择。

别名与简写 · `rlut`

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lut target.lut
print_lut
```

## 工作原理

数据行应按输入数从 1 连续递增，每行先写宽度和面积，再写延迟。若各引脚延迟不同，请按非递减顺序列出。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
read_lut [-vh] <file1> <file2> ... <fileN>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L61) · [`If_CommandReadLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L104)

处理函数中出现的符号 · [`If_LibLutFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L149) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L160) · [`If_LibLutRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L167)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
