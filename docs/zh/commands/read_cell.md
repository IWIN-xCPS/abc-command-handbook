# `read_cell`

[English](../../en/commands/read_cell.md)

将 IF 使用的单元描述文件装入当前会话。读入后用 `print_cell` 核对。

![单元描述记录 → 解析函数与延迟 → IF 单元库](../figures/read_cell.svg)

## 何时用

为 IF 映射器提供自定义单元的函数、面积和延迟。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_cell target.cell
print_cell
```

## 工作原理

每行依次写单元编号、无空格的函数描述、面积及各输入的整数延迟。若延迟项数与解释出的输入数不符，读入器会发出警告。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_cell [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L64) · [`If_CommandReadCell`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L267)

处理函数中出现的符号 · [`If_LibCellFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L305) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L313) · [`If_LibCellRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L320)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
