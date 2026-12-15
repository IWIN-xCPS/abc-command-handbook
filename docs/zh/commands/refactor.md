# `refactor`

[English](../../en/commands/refactor.md)

从一片局部逻辑的真值表重新提取公因子，尝试用更少的与节点实现同一功能。

![两项 (a∧b) ∨ (a∧c) → 提取公因子 a → 合并为 a ∧ (b∨c) · 孤立计算时，AIG 的与节点从三个减为两个。如果其他输出也使用原分支，就可能需要保留它们。](../figures/refactor.svg)

## 何时用

如果电路里多个分支反复使用相同条件，或 [`rewrite`](rewrite.md) 的四输入范围太小，可以试 `refactor`。输入必须是经过 [`strash`](strash.md) 的 AIG，且不含结构选择（choice）节点。加载 `abc.rc` 后可用 `rf` 和 `rfz`，分别对应 `refactor` 和 `refactor -z`。

## 快速上手

```abc
read examples/pilot.blif
strash
print_stats
refactor -v
print_stats
```

`Nodes considered` 是尝试处理的节点数，`Nodes refactored` 是重构成功的节点数。看 `Gain` 和前后两次 `and`，判断总共节省了多少节点。

再试一次，这次先用 [`balance`](balance.md) 调整逻辑树的形状。对比前后两次统计，单独观察重构这一步的效果。

```abc
read examples/pilot.blif
strash
balance
print_stats
refactor -v
print_stats
```

**本例实测。** 直接重构没有节省节点。先平衡再重构，`and` 从 20 降到 19，`lev` 保持 4。逻辑树的形状影响了哪些局部替换能通过收益检查。

## 工作原理

例如 `(a ∧ b) ∨ (a ∧ c)` 可以写作 `a ∧ (b ∨ c)`。在用与门和取反边表示的 AIG 中，前者单独实现需要三个与节点，后者只需两个。但如果其他输出还要用 `a ∧ b` 和 `a ∧ c`，旧节点不能全部删除，提取公因子就未必划算。

1. 从目标节点向输入方向扩展，优先选取分叉后重新汇合的逻辑，用一组边界信号界定局部电路。
2. 在边界信号上计算真值表，导出不可约的积之和表达式，再分解成因式形式。
3. 估算可删除的旧节点数与实际新增的节点数。满足净节省和层级约束时，替换当前 AIG 中的这片逻辑。

### 为什么先做平衡会影响结果

把上例的两个乘积当作根的直接输入，初始割就是 `{ab, ac}`。将 `ab` 展开会得到 `{a, b, ac}`。再展开 `ac` 时，`a` 已经出现过，所以只新增 `c`，得到 `{a, b, c}`。扩展前后仍有 3 个叶子。这就是路径分开又汇合能让同一输入预算覆盖更多逻辑的原因。

`Abc_NodeFindCut` 从两个直接扇入出发。扩展时倾向于引入更少新信号的候选，受叶数和扇出限制。`balance` 改变直接扇入的组合，因此即便输出函数没变，下一次找到的割也可能不同。例二给出了这种顺序效应的实测结果。

### 对照割、可删除节点与净收益

| 旧乘积在别处的用途 | 能释放的旧节点 | 需新建节点 | 净收益 |
|---|---|---|---|
| 两个乘积都是私有的 | 3 | 2 | 1，达到默认门槛。 |
| 一个乘积还在别处使用 | 2 | 2 | 0，需允许零增益。 |
| 两个乘积都另有用户 | 1 | 2 | −1，拒绝。 |

表中假定新分解的两个节点均须新建，且满足层级约束。实际代码临时给割叶增加引用，保护边界不被计作可删除节点，再标记最大无扇出锥并估计新增代价。若图中已有 `b ∨ c` 可直接复用，三行新增数都降为 1。

先看 `Nodes considered` 判断是否访问过候选。若尝试很多却很少采纳，可分别测试 `-z` 和更大的 `-N`，区分是收益门槛还是边界选择在起作用。想改变选割方式，还可对比 [`drf -e`](drf.md)。

## 参数

`refactor [-N n] [-M n] [-C n] [-lzvh]`。数值单独写在参数后面，布尔开关每出现一次就翻转一次。

| 参数 | 默认 | 作用 |
|---|---|---|
| `-N n` | 10 | 局部逻辑的输入数上限。使用 2–15。入口允许 0 和 1，但初始割已有两个输入。 |
| `-M n` | 1 | 普通替换至少净省多少个节点，取非负整数。常量结果单独处理，直接接受。 |
| `-l` | 层级约束开启 | 指定一次会解除约束，逻辑深度可能增加。 |
| `-z` | 关 | 允许零收益。开启后覆盖 `-M`，门槛为 0。`-M 0` 也会开启此项。 |
| `-v` | 关 | 打印重构统计和耗时。 |
| `-h` | — | 显示用法。 |
| `-C n` | 16 | 未列在帮助中，解析器接受非负整数。控制外围逻辑的输入上限，常规命令行不会启用这一步。 |

## 易错点

- `-N` 限制输入数，内部节点数可以更多。每多一个实际输入，完整真值表的行数就会翻倍。
- 源码有 `case 'd'`，但解析串 `NMClzvh` 未包含 `d`。此版本无法通过 `-d` 开启无关项计算，单独调 `-C` 也无法启用。
- 详细统计沿用 `BDD` 标签。这版代码直接计算真值表，随后调用 `Kit_TruthToGraph`。

## 源码与延伸阅读

- [Abc_NodeBuildCutLevelOne_int 按新增信号数选择扩展方向](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcReconv.c#L319-L373)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L109) · [参数、默认值与输入检查](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1007-L1146)
- [局部边界与外围逻辑](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcReconv.c#L256-L302) · [割与重构调用](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L346-L384)
- [真值表与替换条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L152-L220) · [积之和及因式分解](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/kit/kitGraph.c#L356-L370) · [统计输出](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L296-L310)
