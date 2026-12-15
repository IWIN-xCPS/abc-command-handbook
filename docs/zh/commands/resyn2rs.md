# `resyn2rs`

[English](../../en/commands/resyn2rs.md)

在 `resyn2` 的十个步骤间插入八次重代入，逐步扩大局部搜索范围，尝试复用已有信号。

![按 6、8 叶割重代入 → 扩大到 10、12 叶割 → 以 rwz 和平衡收尾 · 每种割大小都在 resyn2 的步骤间穿插两次搜索。第一次允许新增一个节点，第二次允许新增两个。](../figures/resyn2rs.svg)

## 何时用

若 [`resyn2`](resyn2.md) 之后仍怀疑不同输出之间存在可复用的逻辑，尝试 `resyn2rs` 或同义短名 `r2rs`。比较两份脚本时，应从相同的 [`strash`](strash.md) 结果分别开始。

## 快速上手

在手册根目录启动 ABC，先输入 `source abc.rc` 加载示例脚本。

```abc
read examples/lab/adder8.blif
strash
print_stats
resyn2rs
print_stats
```

8 位加法器从 72 个 AND 降至 56 个，仍为 18 层。这个净省 16 个节点的数字属于完整流程，不能全部归到某一次重代入。

```abc
alias r2rs
read examples/lab/shared.blif
strash
print_stats
r2rs
print_stats
```

`alias r2rs` 显示完整展开式。第二个例子从 5 个 AND 降至 3 个，深度保持 2 层。下面可以手算出为什么只需 3 个节点。

## 工作原理

### 四组搜索怎样交错

`rs` 是 [`resub`](resub.md)。每组中的第一次调用用默认 `-N 1`，第二次允许至多新建 2 个节点。`-K` 限制局部边界信号数。各行按从左到右顺序执行。

| 步骤 | 操作 |
|---|---|
| 1–4 | `b → rs -K 6 → rw → rs -K 6 -N 2` |
| 5–8 | `rf → rs -K 8 → b → rs -K 8 -N 2` |
| 9–12 | `rw → rs -K 10 → rwz → rs -K 10 -N 2` |
| 13–16 | `b → rs -K 12 → rfz → rs -K 12 -N 2` |
| 17–18 | `rwz → b` |

去掉所有 `rs` 后恰好剩下 `resyn2`。其余步骤用 [`balance`](balance.md) 重排层级，用 [`rewrite`](rewrite.md) 和 [`refactor`](refactor.md) 改写逻辑，为下一轮提供不同的可用信号。

### 在三个输出之间复用

例二有三个输出。`y = (a ∧ b) ∧ (c ∧ d)` 用 3 个 AND，`ac = a ∧ c` 和 `bd = b ∧ d` 各用 1 个。将 `y` 改成 `ac ∧ bd` 后，旧实现的 3 个节点都可以释放，只需新建根节点。全图剩下 `ac`、`bd` 和 `y`。这个推导给出一种能达到实测规模的实现。仅凭最终计数无法确定是哪一步找到它的。

## 参数

没有独立参数。在加载 `abc.rc` 后用 `alias resyn2rs` 检查脚本。要局部调整 `-K` 或 `-N`，按上表展开并改动相应的 `rs` 调用。

## 易错点

- 本脚本处理普通网络。`&resyn2rs` 是另一层别名，它先 `&put`，再执行本脚本，最后 `&get`。
- `-N 2` 是每次替换的新增节点上限。即使允许新建 2 个节点，仍要求净节省。若主要关心运行时间，先比较 [`resyn`](resyn.md) 或 `resyn2`。

## 源码与延伸阅读

- [resyn2rs 与 r2rs 的完整定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L134-L135)
- [作为对照的 resyn2](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L111)
- [重写、因式分解和重代入的短名](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L88)
- [&resyn2rs 的工作区转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L138)
- [Abc_CommandResubstitute 中 K 与 N 的默认值](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L637-L691)
- [从直接替换到多节点的分阶段搜索](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L2006-L2083)
- [alias 查询和定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572)
- [多步别名展开和参数转发](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- 算法背景见 [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) · [Standardizing Boolean Transforms](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf)。
