# `print_profile`

[English](../../en/commands/print_profile.md)

打印当前 GENLIB 库中使用计数大于零的门。普通映射的实例清单请看 `print_gates`。

![已记录的门计数 → 显示正计数条目 → 比较三个单元的次数 · 计数来自 teaching.profile，其中 NOR2 记录了 4 次使用。单独读取另一份电路不会更新这份统计。](../figures/print_profile.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read_profile`](read_profile.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read_profile examples/mapping/teaching.profile
print_profile
```

输出示例

```text
AND2                           1
AND3                           3
INV                            2
MUX2                           1
NOR2                           4
XOR2                           2
```

## 工作原理

示例中 `NOR2 4` 表示载入的记录给 NOR2 计了 4 次。即使还没读入电路也能打印这个值，因为记录保存在门库里。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
print_profile [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | **不生效**。不会缩短统计输出。 | — |
| `-a` | **不生效**。不会改变统计范围。 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L208) · [`Mio_CommandPrintProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L806)

处理函数中出现的符号 · [`Mio_LibraryWriteProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L844)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_profile`](read_profile.md) · [术语表](../glossary.md)
