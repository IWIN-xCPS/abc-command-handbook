# `&reveng`

[English](../../en/commands/gia-reveng.md)

用仿真比较当前图与 AIGER 文件的结构相似性，辅助定位对应信号。相似度不能证明等价。

![当前图与 AIGER 电路 → 对照仿真轨迹 → 可能对应的信号](../figures/gia-reveng.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&write`](gia-write.md) → [`&b`](gia-b.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&write ref.aig
&b
&reveng ref.aig
```

生成文件 · `ref.aig`

输出示例

```text
Comparing two AIGs using 4 simulation words.
Hierarchical: pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.00)  mem = 0.00 MB
Flat:         ref      : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Simulating 256 patterns through the second (flat) AIG leads to 30 unique objects (100.00 % out of 30). Const0 = 0. Const1 = 0.
Vector has 0 entries: { }
The first (hierarchical) AIG has 20 (66.67 %) matches, 10 (33.33 %) mismatches, including 0 (0.00 %) on the boundary.  Time =     0.00 sec
```

## 工作原理

本例用 256 组输入比较平衡前后的图，报告 10 个未匹配对象，其中边界对象为 0。内部信号的仿真签名可以改变，即使接口行为仍相同。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
&reveng [-W num] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 仿真信息所用的 64 位字数 | 4 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L128) · [`Abc_CommandAbc9RevEng`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3685)

处理函数中出现的符号 · [`Gia_ManCompareSims`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3687) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3729)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&write`](gia-write.md) · [`&b`](gia-b.md) · [术语表](../glossary.md)
