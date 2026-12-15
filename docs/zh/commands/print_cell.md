# `print_cell`

[English](../../en/commands/print_cell.md)

查看由 `read_cell` 加载的 IF 单元库，确认当前可供匹配的单元描述。

![IF 单元库条目 → 查看输入引脚数 → 核对列出的延迟值](../figures/print_cell.svg)

## 何时用

示例准备步骤 · [`read_cell`](read_cell.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_cell target.cell
print_cell
```

## 工作原理

核对 `Inputs` 与 `Delays` 的列数。打印循环遇到首个非正延迟就停止，若显示的引脚偏少，应回查源文件中是否有 0。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_cell [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L65) · [`If_CommandPrintCell`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L349)

处理函数中出现的符号 · [`If_LibCellPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L382)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_cell`](read_cell.md) · [术语表](../glossary.md)
