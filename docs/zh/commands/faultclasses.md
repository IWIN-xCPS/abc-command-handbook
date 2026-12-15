# `faultclasses`

[English](../../en/commands/faultclasses.md)

对映射网表中的故障做等价分类，减少测试时重复覆盖的目标。生成模式会写出故障表。

![映射网表中的故障 → 比较可观测影响 → 故障等价类](../figures/faultclasses.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
faultclasses -g
```

生成文件 · `examples/pilot_faults.txt`

输出示例

```text
Generated fault list "examples/pilot_faults.txt" for network "pilot" with 13 nodes and 73 faults.
```

## 工作原理

`-g` 为 13 个节点生成 73 个故障条目。要知道其中多少个在外部观测上等价，还需用 `read_fins` 载入该表再进行分类。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
faultclasses [-gcsvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-g` | 切换是否为当前已映射网络生成故障表 | 否 |
| `-c` | 切换是否仅在故障表中列出固定型故障（stuck-at） | 否 |
| `-s` | 切换是否检测时序等价类 | 否 |
| `-v` | 切换计算过程中的详细输出 | 否 |
| `-w` | 切换是否打印最终故障等价类 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

示例会写出 `examples/pilot_faults.txt`。若需保留之前的故障列表，请先另存。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L92) · [`Abc_CommandFaultClasses`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L146)

处理函数中出现的符号 · [`Abc_NtkDetectClassesTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L148) · [`Abc_NtkGenFaultList`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L149) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L191) · [`Abc_NtkSpec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L191)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
