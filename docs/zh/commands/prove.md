# `prove`

[English](../../en/commands/prove.md)

交替使用 SAT 求解、逻辑改写和等价节点合并，判断单输出组合网络能否输出 1。

![按冲突预算调用 SAT → 未决时尝试化简 → 在归约后的逻辑上重试 · 若 m = f ⊕ g，满足赋值就能展示差异，无解则证明相等。单独达到冲突上限并不能判定哪一种成立。](../figures/prove.svg)

## 何时用

已有一个组合 [`miter`](miter.md)，想在直接 [`sat`](sat.md) 求解遇到困难时化简它，可用这个命令。要比较两个文件并保留当前网络，参见 [`cec`](cec.md)。

## 快速上手

```abc
miter examples/flows/and.blif examples/flows/or.blif
prove -v
```

看 `ITERATION 1` 后的 `SAT solving` 和 `SATISFIABLE`。输入 `a=1,b=0` 即可区分与门和或门。第一轮 SAT 已得出答案，虽然日志写着 `Rewriting = yes`，这次无需执行改写。

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
prove -r -f
print_status
```

`-r -f` 关闭两种化简，直接检查蕴含违例 `AND ∧ ¬OR`。`UNSATISFIABLE` 和 `Status = 1` 说明违例不可能发生。

## 工作原理

### 一轮中发生了什么

命令复制当前 AIG，或先把逻辑网络转换成 AIG。每轮先在给定冲突预算内求解。未决时，依次尝试 [`rewrite`](rewrite.md)、[`refactor`](refactor.md) 和 [`balance`](balance.md)，每次变换后检查目标是否变成常量。

随后 FRAIG 用仿真提出可能等价的节点，再用 SAT 验证能否合并。例如 `a ∧ (b ∨ c)` 和 `(a ∧ b) ∨ (a ∧ c)` 结构不同，若能证明两者相等，其异或就可化为 0。

### 如何看预算

默认主 SAT 冲突预算从 5000 开始逐轮翻倍，FRAIG 从 2 开始逐轮乘 8。迭代结束仍未决时，可选用 BDD，再尝试一次 SAT。最终 `UNDECIDED` 表示没有结论。

## 参数

`prove [-N num] [-C num] [-F num] [-G num] [-L num] [-I num] [-rfbvh]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `-N` | 6 | 迭代轮数上限。 |
| `-C` | 5000 | 第一轮主 SAT 冲突预算。 |
| `-F` | 2 | 第一轮 FRAIG 冲突预算。 |
| `-G` | 8 | 每轮 FRAIG 预算的乘数。 |
| `-L` | 0 | 最后一次 SAT 的冲突预算。0 不限。 |
| `-I` | 0 | 迭代流程的累计子句检查预算。0 不限。 |
| `-r` | 开 | 允许改写、重构和平衡。 |
| `-f` | 开 | 允许 FRAIG 合并等价节点。 |
| `-b` | 关 | 在支持 CUDD 的构建上启用 BDD 尝试。 |
| `-v` | 关 | 显示资源预算和各轮结果。 |
| `-h` | — | 打印用法。 |

## 易错点

- 当前网络会被处理后的副本替换。输入需要无寄存器且只有一个输出。
- `-r -f` 走直接 SAT 分支，只取 `-L` 作为冲突上限，跳过迭代、BDD 和 `-I`。单独设置 `-C` 无法限制最后一次求解。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L110) · `abcCec.c`
- [入口、输入约束与网络替换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1347-L1510) · `abcCec.c`
- [迭代默认值](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fraig/fraigMan.c#L43-L78) · `fraigMan.c`
- [直接求解与迭代顺序](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcProve.c#L85-L192) · `abcProve.c`
- [BDD 与最终 SAT](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcProve.c#L194-L235) · `abcProve.c`

- [Improvements to Combinational Equivalence Checking](https://people.eecs.berkeley.edu/~alanmi/publications/2006/iccad06_cec.pdf) 讨论如何结合逻辑变换与 SAT 检查等价性。
