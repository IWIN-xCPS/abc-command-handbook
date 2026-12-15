# `read_jsonc`

[English](../../en/commands/read_jsonc.md)

从 JSONC 网表构造网络，先检查库和单元名称是否匹配。

![JSONC 网表 → 查找库单元 → 逻辑网络](../figures/read_jsonc.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`write_jsonc`](write_jsonc.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_jsonc cells.json
read_jsonc cells.json
print_stats
```

生成文件 · `cells.json`

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## 工作原理

样例从单元连接重建了 13 个节点。核对门名和引脚顺序后再做时序分析。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_jsonc [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L143) · [`IoCommandReadJsonc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1891)

处理函数中出现的符号 · [`Jsonc_ReadNetwork`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1893)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_jsonc`](write_jsonc.md) · [术语表](../glossary.md)
