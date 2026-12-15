# `write_scl`

[English](../../en/commands/write_scl.md)

把已解析的 Liberty 数据写为 SCL 库文件，之后可用 `read_scl` 恢复该模型。

![已解析的 Liberty 模型 → 保存提取数据 → 供 read_scl 使用的库文件](../figures/write_scl.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
write_scl cached.scl
```

## 工作原理

`write_scl` 将库数据序列化为二进制字节流。需要检查单元函数或做文本差异比较时，可从同一会话再用 `write_lib` 导出文本。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
write_scl [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L110) · [`Scl_CommandWriteScl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L646)

处理函数中出现的符号 · [`Abc_SclWriteScl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L680)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [术语表](../glossary.md)
