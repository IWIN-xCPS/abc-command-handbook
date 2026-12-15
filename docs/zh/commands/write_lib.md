# `write_lib`

[English](../../en/commands/write_lib.md)

将内存中的 Liberty 库重新序列化为文本，便于检查 ABC 读入并保留的单元信息。

![内存中的 Liberty 库 → 写出保留的单元信息 → Liberty 文本](../figures/write_lib.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
write_lib exported.lib
```

## 工作原理

导出的内容反映当前内存中的单元属性。例如用 `read_lib -u` 将所有单元面积设为 1 后，导出文件也会记录这些改过的面积。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
write_lib [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L106) · [`Scl_CommandWriteLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L369)

处理函数中出现的符号 · [`Abc_SclWriteLiberty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L403)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [术语表](../glossary.md)
