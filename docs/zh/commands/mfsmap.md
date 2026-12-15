# `mfsmap`

[English](../../en/commands/mfsmap.md)

在已映射单元网络中利用无关条件优化。默认以初始 GENLIB 模块延迟为界降低面积。

![已映射的单元网络 → 利用无关条件 → 在延迟限制下优化面积](../figures/mfsmap.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
mfsmap
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## 工作原理

示例的 `area = 20.00` 和 `delay = 4.90` 取决于所用单元库。两个逻辑功能相同的单元可能面积和延迟不同，因此 `nd = 13` 本身不能衡量优化收益。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
mfsmap [-a|-d] [-RIOVFKLHSMCNPWDE <num>] [-trmzespTlvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-R <num>` | 完整优化迭代次数上限，至少为 1 | 1 |
| `-I <num>` | 传递扇入锥的层数，至少为 1 | 100 |
| `-O <num>` | 传递扇出锥的层数（num ≥ 0） | 100 |
| `-V <num>` | 传递扇入及传递扇出锥的层数，至少为 1 | 100 |
| `-F <num>` | 跳过高扇出节点所用的扇出数上限（num ≥ 1） | 10 |
| `-K <num>` | 变量数上限，取 2 到 8 | 6 |
| `-L <num>` | 最大无扇出锥的最小规模，仅用于面积模式 | 1 |
| `-H <num>` | 最大无扇出锥的最大规模，仅用于面积模式 | 3 |
| `-S <num>` | 每个节点的分解尝试次数上限，取 1 到 4 | 1 |
| `-M <num>` | 候选窗口的节点数上限（0 表示不限） | 0 |
| `-C <num>` | 单次 SAT 求解的冲突数上限（0 表示不限） | 0 |
| `-N <num>` | 每轮尝试的节点数上限，0 表示全部 | 0 |
| `-P <num>` | 指定要尝试的节点，0 表示不指定 | 0 |
| `-W <num>` | 时序窗口的百分比，取 0 到 100 | 1 |
| `-D <num>` | 关键时序的延迟差，单位为皮秒 | 0 |
| `-E <num>` | 延迟与面积的折算关系，每单位面积对应的皮秒数 | 0 |
| `-T` | 切换打印延迟分布统计 | 否 |
| `-a` | 最小化面积，不施加延迟约束 | — |
| `-r` | 切换按逆拓扑顺序最小化面积 | 否 |
| `-m` | 切换识别多输入与门和或门 | 否 |
| `-z` | 切换是否允许零收益替换 | 否 |
| `-e` | 切换增加搜索投入 | 否 |
| `-s` | 切换使用仿真 | 否 |
| `-p` | 切换是否打印分解结果 | 否 |
| `-d` | 最小化延迟，仅当延迟下降时允许面积增加，与 -P 合用时例外 | — |
| `-t` | 面积模式下保持初始 GENLIB 延迟，默认启用并覆盖 -a | — |
| `-l` | 切换打印单元库使用统计 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L75) · [`Abc_CommandMfs3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L113)

处理函数中出现的符号 · [`Abc_NtkPerformMfs3Rounds`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L115) · [`Sfm_ParSetDefault3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L116) · [`Abc_CommandAmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L379) · [`Abc_CommandMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L379) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L383)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
