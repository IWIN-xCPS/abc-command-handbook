# `read_super`

[English](../../en/commands/read_super.md)

加载预计算的超级门匹配库。先读入构成这些门树的基础 GENLIB 库。

![超级门库 → 关联基础 GENLIB 门 → 预计算的匹配项](../figures/read_super.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md)

别名与简写 · `rsup = read_super mcnc5_old.super`

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_genlib cells.genlib
read_super cells.super
```

## 工作原理

若只想排除少数基础门，可用 `-e` 指定排除清单。超级门库构造成功后才替换会话里的旧库。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_super [-ovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-e file` | 含待排除 GENLIB 门名的文件 | — |
| `-o` | 切换使用旧文件格式 | new |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L50) · [`Map_CommandReadLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L82)

处理函数中出现的符号 · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L134) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L138) · [`Map_SuperLibCreate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L152) · [`Map_SuperLibFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapper.c#L161)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
