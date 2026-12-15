# `balance`

[English](../../en/commands/balance.md)

把串得太深的与门重新配对，尽量让更多计算并行完成。结果是一个新的与反相器图（AIG），它会替换当前网络。

![四输入与的三层串联和两层平衡树](../figures/balance.svg)

## 何时用

当一串与门拉长了输入到输出的路径，先试 `balance`（简写 `b`）。如果目标是减少与门数量，还可以配合 [`rewrite`](rewrite.md)。已有网络即可运行。若输入还不是 AIG，命令会先尝试 [`strash`](strash.md)。

## 快速上手

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
```

显式执行 `strash` 是为了在同一种表示下比较两次统计。先看 `lev`（逻辑层数），再看 `and`（与节点数）。即使节点数不变，路径也可能变短。

重新读入原电路，允许复制共享逻辑，比较最终的两项指标。

```abc
read examples/pilot.blif
strash
balance -d
print_stats
```

**本例实测。** 原 AIG 有 20 个与节点、7 层。普通 `balance` 得到 20 个与节点、4 层，`balance -d` 得到 21 个与节点、4 层。本例中，允许复制多花了一个节点，却没有进一步降低深度。

### 对照实验

每格为 **与节点数 / AIG 层数**。第一列结果只做结构哈希，后三列分别从同一张图开始平衡。

| 电路 | `strash` | `balance` | `balance -d` | `balance -s` |
| --- | --- | --- | --- | --- |
| `pilot` | 20 / 7 | 20 / 4 | 21 / 4 | 21 / 4 |
| `shared` | 5 / 2 | 5 / 2 | 5 / 2 | 5 / 2 |
| `adder8` | 72 / 18 | 72 / 18 | 80 / 18 | 80 / 18 |
| `mux16` | 45 / 8 | 45 / 8 | 45 / 8 | 45 / 8 |
| `i10` | 2675 / 50 | 2396 / 37 | 3153 / 36 | 3153 / 36 |

`adder8` 的进位逐位传递，默认平衡仍有 18 层。允许复制后多出 8 个与节点，深度没变。`i10` 则能用额外 757 个与节点把 37 层降到 36 层。除非这一层能改善最终映射的时序，否则优先保留较小的图。

从手册根目录启动已加载 `abc.rc` 的 ABC，运行 `read examples/lab/adder8.blif; strash; balance -d; print_stats; cec examples/lab/adder8.blif`。每次对照另开会话。将 `balance -d` 换成 `balance` 或 `balance -s`，或删去这一步。末尾的 `cec` 对照原始输入检查等价性。

`pilot` 在 `examples/`，其余三个 BLIF 在 `examples/lab/`。`i10` 是外部对照，手册不附该文件。参见[输入与复现方法](../experiments.md)。

## 工作原理

假设四个输入同时到达，且中间结果没有其他用途。计算 `((a ∧ b) ∧ c) ∧ d` 要串联三层与门。改为 `(a ∧ b) ∧ (c ∧ d)` 后，第一层可以同时计算两对输入。两种结构都用三个与门，后者只有两层。

ABC 将一段连续的与逻辑展开，按照输入的逻辑层级重新配对，优先合并较早就绪的信号。允许的配对中，优先复用已有节点。取反边会截断这段与逻辑，默认遇到多个地方共用的节点时也会停止展开。

### 手算一次有早有晚的输入

给每个主输入标上第 0 层，每个 AND 的输出层级为 `1 + max(左输入层级, 右输入层级)`。沿边取反不增加 AND 层级。假设待合并的是 `a, b, c, t`，前三个信号在第 0 层就绪，另一个子电路的输出 `t` 到第 3 层才就绪。先把 `t` 当作不可展开的边界。

| 结合顺序 | 逐步计算 | 输出层级 |
|---|---|---|
| `((t ∧ a) ∧ b) ∧ c` | `t` 之后连续三次串行计算，依次到达 4、5、6 层。 | 6 |
| `(t ∧ a) ∧ (b ∧ c)` | 两个子树分别在第 4、1 层就绪，再合并。 | 5 |
| `t ∧ ((a ∧ b) ∧ c)` | 先合并早到信号，第 2 层算完三个输入的积，然后只等 `t`。 | 4 |

三种写法各需 3 个 AND。最后一种看起来左右不对称，但 `t` 至少还要经过一个 AND，所以第 4 层已是这个例子能做到的下界。仅按叶子数量把树分成两半，会错过信号到达时间的差异。

### 从一张有共享的图中找出可重排的树

1. **确定边界。** 从根向输入方向收集可以打平的 AND。`¬(a ∧ b) ∧ c` 不能直接展成三个正相输入，取反边必须保留。遇到多用户节点，默认也把它作为一个整体。
2. **处理重复输入。** 同一信号出现两次只需保留一次，因为 `x ∧ x = x`。若同一片 AND 逻辑同时用到 `x` 和 `¬x`，其结果恒为 0。
3. **逐对合并。** 在新图中按层级降序排列边界信号，取最早的信号。默认在与第二早信号同层的候选中，优先选择能复用已有 AND 的伙伴。把合并结果按层级插回，重复至只剩一个根。
4. **复用已建结果。** 从不同输出访问同一旧节点时，已得到的新节点可以直接返回。这也说明为何单棵树的最优形状不一定给整张图带来最少节点。

### 如何选择开关

示例中的 `match` 是八输入连乘。单链需要 7 层，若八个输入同时到达，独立平衡树只需 3 层。实际还有 `mux` 和 `parity` 两个输出，且 `a ∧ b` 同时供多条支路使用。`print_stats` 给出的 4 层是**所有输出的最大深度**，不能据此断定 `match` 恰好有 4 层。

| 要解决的问题 | 建议比较 | 判断依据 |
|---|---|---|
| 长链拖慢输出 | 默认 `balance` 与原图 | `lev` 先降，`and` 可以不变。 |
| 一个共享节点挡住多条深路径的重排 | 重新载入后试 `balance -d` | 只有额外节点换来值得保留的层级改善时才采用。 |
| 重视中间项复用 | 重新载入后试 `balance -l` | 可选更晚的伙伴，需重新检查深度。 |
| 期望提取公因子或利用布尔恒等式 | [`refactor`](refactor.md) 或 [`rewrite`](rewrite.md) | 单靠 AND 的结合律无法完成分配律变换。 |

比较各方案时始终从同一输入开始。对组合电路，用 [`cec`](cec.md) 独立检查函数。若需要知道哪个输出限制深度，分别检查各输出的逻辑锥。

## 参数

`balance [-ldsxvh]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认 | 作用 |
|---|---|---|
| `-l` | 层级优先开启 | 指定一次会放宽配对的层级限制，给节点复用更多机会。 |
| `-d` | 关 | 允许跨越共享节点展开与逻辑，可能复制节点。 |
| `-s` | 关 | 标记并统计关键路径节点，也会放宽共享节点限制。 |
| `-x` | 关 | 改走能识别多输入异或结构的平衡流程。 |
| `-v` | 关 | 配合 `-x` 打印统计，普通与门流程不接收此开关。 |
| `-h` | — | 显示用法。 |

## 易错点

- `-s` 的帮助文字强调关键路径，但这一版收集与门时只判断 `-s` 是否开启，没有逐个检查关键路径标记。因此复制范围可能更广。
- `-x` 走独立实现，`-d` 和 `-s` 不会传入该分支。
- `lev` 衡量 AIG 深度。要判断实际电路延迟，还需看映射后的单元与布线。

## 源码与延伸阅读

- [Abc_NtkBalance 创建新图并控制关键路径标记](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L53-L82)
- [Abc_NtkBalancePerform 从组合输出访问各逻辑锥](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L102-L134)
- [Abc_NodeBalanceFindLeft 确定候选伙伴的层级范围](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L154-L177)
- [Abc_NtkMarkCriticalNodes 用一层余量标记节点](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L612-L620)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L103-L104) · [输入转换、参数与网络替换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L170-L261)
- [配对与复用](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L192-L216) · [重建与门树](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L241-L286) · [展开边界](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L345-L373) · [异或分支](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L4385-L4405)
- [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) 介绍平衡与重写如何交替使用。
