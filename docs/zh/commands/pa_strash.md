# `pa_strash`

[English](../../en/commands/pa_strash.md)

把已布局的单元网络转换为结构哈希 AIG，让新节点继承来源单元的中心位置。

![已布局单元 → 对与节点做结构哈希 → 继承单元中心坐标](../figures/pa_strash.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`pa_place`](pa_place.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
pa_place
pa_strash
pa_stats
```

输出示例

```text
pa_stats: nodes = 20  HPWL = 37.941  overflow = 0.2206
```

## 工作原理

一个库单元可能拆出多个与节点，它们最初位于同一处。示例转换后的 `nodes = 20` 统计与图节点，不能用它推断原来的单元数。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
pa_strash [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L389) · [`Pa_CommandStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L322)

处理函数中出现的符号 · [`Pa_ManHasPlacement`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L337) · [`Pa_ManBeginMappedUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L338) · [`Pa_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L343) · [`Pa_ManAbortMappedUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L346) · [`Pa_ManFinishMappedUnmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L350)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [术语表](../glossary.md)
