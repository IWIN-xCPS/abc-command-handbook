# `write_profile`

[English](../../en/commands/write_profile.md)

只将当前门库使用记录中计数为正的条目写入文件。尚未加载使用记录时文件可能为空。

![门库使用记录 → 保留正计数 → 门使用统计文件](../figures/write_profile.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read_profile`](read_profile.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read_profile examples/mapping/teaching.profile
write_profile copy.profile
```

生成文件 · `copy.profile`

输出示例

```text
The current profile is written into file "copy.profile".
```

## 工作原理

教学记录中有六个门名，计数相加为 13，因而导出的是六行。将它与同一份 GENLIB 配套保存，重新读入时才能按门名匹配。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
write_profile [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L207) · [`Mio_CommandWriteProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L743)

处理函数中出现的符号 · [`Mio_LibraryWriteProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L782)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_profile`](read_profile.md) · [术语表](../glossary.md)
