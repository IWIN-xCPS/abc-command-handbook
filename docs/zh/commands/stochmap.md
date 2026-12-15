# `stochmap`

[English](../../en/commands/stochmap.md)

把已映射网络拆成随机分区，对每个分区应用给定综合脚本。先限制并发度和时间，使用可信脚本。

![映射后的网络 → 随机划分分区 → 逐分区运行脚本](../figures/stochmap.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
stochmap -I 1 -T 5 -v phase_map
```

## 工作原理

先看 `-v` 的 `Using` 一行。小型示例若显示 `0 -> 0 partitions`，就没有分区执行脚本，面积不变也无法说明脚本本身的效果。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
stochmap [-NITSP <num>] [-ovh] <script>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 单个分区的最大支持集大小 | 14 |
| `-I <num>` | 优化迭代次数 | 1 |
| `-T <num>` | 超时时间（秒，0 表示不限时） | 0 |
| `-S <num>` | 用户指定的随机种子（0 ≤ num ≤ 100） | 0 |
| `-P <num>` | 并发进程数，范围为 1 到 100 | 1 |
| `-o` | 切换使用重叠分区 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L82) · [`Abc_CommandStochMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1213)

处理函数中出现的符号 · [`Mio_IntallAndLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1216) · [`Abc_NtkStochMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1217) · [`Abc_NtkDarAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1298) · [`Amap_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1300) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1327)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
