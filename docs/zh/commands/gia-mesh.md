# `&mesh`

[English](../../en/commands/gia-mesh.md)

用 SAT 探索小型与反图在给定网格和时间范围内的实现。要求一个组合输出且组合输入不超过二十个。

![单输出与反图 → 约束网格与时间 → 用 SAT 检查可行性](../figures/gia-mesh.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&mesh -X 3 -Y 3 -T 3
```

输出示例

```text
The graph has 2 inputs: a b   and 1 nodes: c=ab
SAT variable count is 207 (27 time vars + 27 graph vars + 144 config vars + 9 aux vars)
Finished adding 197 clauses. Started solving...
…
 1     *   c1   b0
 2     *   a0    *
```

## 工作原理

先用 `&ps` 看深度。若与图有 4 层，`-T 3` 会在调用 SAT 前被拒绝，增大网格宽度也无法通过这个检查。两输入与门在 `3 × 3` 网格上只占用一个活跃单元。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
&mesh [-XYT num] [-sh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-X num` | 网格水平尺寸（X ≥ 3） | 4 |
| `-Y num` | 网格垂直尺寸（Y ≥ 3） | 4 |
| `-T num` | 网格延迟（T ≥ 2） | 3 |
| `-s` | 切换使用新的 SAT 求解器 Satoko | 是 |
| `-h` | 显示命令用法 | — |
| `-v` | **仅帮助列出**。切换详细输出 | 是 |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L85) · [`Abc_CommandAbc9Mesh`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1760)

处理函数中出现的符号 · [`Bmc_MeshTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1762) · [`Bmc_MeshTest2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1763) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1825) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1830) · [`Gia_ManLevelNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1835)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
