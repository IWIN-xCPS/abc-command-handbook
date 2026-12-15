# `print_box`

[English](../../en/commands/print_box.md)

查看已加载的盒库，核对复杂模块边界及其时序模型是否与设计匹配。

![盒延迟表 → 输出行与输入列的交点 → 弧延迟或无连接](../figures/print_box.svg)

## 何时用

示例准备步骤 · [`read_box`](read_box.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_box blocks.box
print_box
```

## 工作原理

延迟表每行对应一个输出，每列对应一个输入。普通格式中的短横线表示该输入到输出没有时序弧，数值 0 则表示存在零延迟弧。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_box [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L68) · [`If_CommandPrintBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L488)

处理函数中出现的符号 · [`If_LibBoxPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L521)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_box`](read_box.md) · [术语表](../glossary.md)
