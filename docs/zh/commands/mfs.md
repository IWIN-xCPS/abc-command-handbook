# `mfs`

[English](../../en/commands/mfs.md)

利用局部窗口中下游观察不到的输入组合简化节点。窗口范围和冲突限制共同控制开销。

![节点 x 驱动 y = x·en → en = 0 时屏蔽 x → en = 1 时可观察 x · 若这是 x 通往输出的唯一路径，则 en = 0 时改变 x 不影响输出。可以利用这部分自由度简化 x。](../figures/mfs.svg)

## 何时用

本例使用普通工作区中已映射到查找表的网络。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
if -K 4
mfs
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    22  lev = 3
```

## 工作原理

若节点 `x` 唯一的用户计算 `x ∧ en`，那么 `en = 0` 时无论怎样修改 `x`，下游结果都不变。优化器可利用这部分自由度简化 `x`。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
mfs [-WFDMLC <num>] [-draestpgcvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W <num>` | 传递扇出锥的层数（num ≥ 0） | 2 |
| `-F <num>` | 跳过高扇出节点所用的扇出数上限（num ≥ 1） | 30 |
| `-D <num>` | 尝试处理的节点最大深度（0 表示不限） | 20 |
| `-M <num>` | 候选窗口的节点数上限（0 表示不限） | 300 |
| `-L <num>` | 再综合后允许的节点层数最大增量（num ≥ 0） | 0 |
| `-C <num>` | 单次 SAT 求解的冲突数上限（0 表示不限） | 5000 |
| `-d` | 切换冗余消除 | 否 |
| `-r` | 切换重代入与利用无关条件的最小化 | resub |
| `-a` | 在仅优化面积和同时优化面积与边数之间切换 | area+edges |
| `-e` | 切换高强度重代入搜索 | 否 |
| `-s` | 切换是否评估边交换 | 否 |
| `-t` | 切换使用额外的独热编码条件 | 否 |
| `-p` | 切换考虑功耗的优化 | 否 |
| `-g` | 切换使用新 SAT 求解器 | 否 |
| `-c` | 切换打印每个节点的关心集 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-w` | 切换各节点的详细统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L71) · [`Abc_CommandMfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L229)

处理函数中出现的符号 · [`Abc_NtkMfsParsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L235) · [`Abc_NtkMfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L359)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`if`](if.md) · [术语表](../glossary.md)
