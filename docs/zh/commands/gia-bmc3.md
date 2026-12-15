# `&bmc3`

[English](../../en/commands/gia-bmc3.md)

用 CaDiCaL 增量检查 GIA 的连续时帧。达到帧上限仍未命中时，只能报告已检查的范围。

![第 0 帧 → 增量扩展 CaDiCaL 实例 → 逐帧检查](../figures/gia-bmc3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
&get
&bmc3 -F 5
```

输出示例

```text
Problem "pipeline" is SATISFIABLE (solved by bmc3-cadical). Time = 0.001000 sec
```

## 工作原理

此例的 `SATISFIABLE` 表示找到了使坏输出为 1 的轨迹。若使用间隔探测，找到的轨迹可能比最短反例更长。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&bmc3 [-FTCKMJ <num>] [-aeipwvsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 最大检查帧数（0 表示不限） | 0 |
| `-T <num>` | 实际运行时限（秒，0 表示不限，最大 86400） | 0 |
| `-C <num>` | 每次查询的冲突次数上限（0 表示不限） | 0 |
| `-K <num>` | 生成 CNF 的割大小（3–9） | 6 |
| `-M <num>` | 估计内存预算（MiB，0 表示不限） | 8192 |
| `-J <num>` | 困难查询后探测后续时帧的间隔（0 表示关闭） | 0 |
| `-a` | 切换是否提前按活跃度进行 SAT 搜索 | 否 |
| `-e` | 切换是否对常量前缀做事件驱动仿真 | 是 |
| `-i` | 切换是否预处理同构的时序性质逻辑锥 | 否 |
| `-p` | 切换是否执行寄存器清扫和不含平衡步骤的重写 | 否 |
| `-w` | 切换是否从任意状态开始做短程安全性检查 | 是 |
| `-v` | 切换是否报告已检查完的时帧 | 否 |
| `-s` | 切换是否隐藏最终结果 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L142) · [`Abc_CommandAbc9Bmc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4835)

处理函数中出现的符号 · [`Bmc_GiaSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4839) · [`Bmc_GiaPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4895) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4903)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
