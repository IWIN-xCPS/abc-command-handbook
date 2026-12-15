# `drw`

[English](../../en/commands/drw.md)

用 DAR 在结构哈希 AIG 上做局部重写，或用非零 `-K` 切换到重代入算法。

![割的局部真值表 → 查找 NPN 等价实现 → 计算节省的与节点数 · 若移除旧根能释放三个与节点，而候选实现的三个与节点中已有两个可复用，只需新增一个，净收益为二。](../figures/drw.svg)

## 何时用

先运行 [`strash`](strash.md)。若想控制每个节点保留多少个割、每类函数试多少个库实现，选择默认模式。若想用周围已有信号重建目标，尝试 `drw -K 6`，并与独立的 [`resub`](resub.md) 比较。

## 快速上手

```abc
read examples/lab/adder8.blif
strash
print_stats
drw -l -v
print_stats
```

第一次保持层级约束，查看 `Beg`、`End`、`Gain`。8 位加法器从 72 个 AND 降到 64 个，仍是 18 层。

```abc
read examples/lab/adder8.blif
strash
print_stats
drw -K 6 -l -v
print_stats
```

重新加载同一加法器。`DAR_RESUB` 一行的 `commits=16` 表示实际采纳的替换次数，`gain=16` 表示累计净省 16 个节点。最终为 56 个 AND、18 层。这两个数字在其他电路上未必相同。

## 工作原理

### 默认模式怎样衡量替换

割是截断通往根节点的所有输入路径的一组信号。把它们当作局部输入，就能用真值表描述根节点。DAR 将三叶割补到四个位置，按输入取反、置换和输出取反等价关系（NPN）查找四输入库。`-C` 控制保留多少种边界，`-N` 控制在一个函数类中看多少种实现。

假设删除旧根能释放 3 个 AND，一个新实现同样需要 3 个 AND，但其中 2 个已经由图中其他部分保留。只需新建 1 个，净省 `3 − 1 = 2`。这时 `-M 2` 允许该候选，`-M 3` 将排除它。增益相同时优先较浅的实现。常量和可直接连线的单文字走提前替换路径，绕过库候选的门槛。

### 非零 K 改变了算法

`drw -K 6` 将搜索交给 DAR 的重代入实现。它尝试用现有信号构造等价表达式。割可有 6 个叶子，四输入库本身没有扩大。两次实验的差距不能只归因于割大小。

## 参数

`drw [-C n] [-N n] [-M n] [-flzrvwh]   /   drw -K 4..10 [-lv]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-C` | 8 | 每个根节点保留的割数上限。 |
| `-N` | 5 | 每个函数类优先尝试的子图数上限。内部编号 1 的特殊类保留全部子图。 |
| `-M` | 1 | 库候选最少须净省的 AND 数，`0` 等效于启用 `-z`。 |
| `-K` | 0 | `0` 走库重写，`4–10` 启用重代入并指定割大小。 |
| `-f` | 开 | 维护显式扇出信息。 |
| `-l` | 关 | 启用层级约束，两种模式均可用。 |
| `-z` | 关 | 接受零增益替换。打开时会把 `-M` 设为 0。 |
| `-r` | 开 | 按启发式条件回收割存储。 |
| `-v` | 关 | 打印当前模式的统计。 |
| `-w` | 关 | 配合 `-v` 打印按函数类细分的统计。 |
| `-h` | — | 显示用法。 |

使用非零 `-K` 时只有 `-l`、`-v` 能配合使用。只要写过 `-C`、`-N`、`-M`、`-f`、`-z`、`-r` 或 `-w`，即使把开关写两次恢复默认值，也会触发用法提示。

## 易错点

- [`rewrite`](rewrite.md) 默认启用层级约束，`drw` 默认关闭。把 `-l` 原样搬过来会产生相反效果。
- 首行和次行可能都有 `Tried`，分别属于节点和割的统计。衡量节省时以 `Gain` 和前后 `print_stats` 为准。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L116)
- [Abc_CommandDRewrite 解析参数与模式互斥条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1428-L1560)
- [Abc_NtkDRewrite 在两种图表示间转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1736-L1770)
- [Dar_ManDefaultRwrParams 与 Dar_ManRewrite 选择后端](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darCore.c#L51-L106)
- [割回收、直接替换和增益门槛](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darCore.c#L129-L203)
- [Dar_LibPrepare 分配各类候选](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darLib.c#L492-L516)
- [候选评分与深度比较](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darLib.c#L934-L983)
- [详细统计的输出条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darMan.c#L69-L123)
- [Dar_ManResubRewrite 的独立入口](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darResub.c#L2029-L2071)
- 算法背景见 [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) · [Standardizing Boolean Transforms](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf)。
