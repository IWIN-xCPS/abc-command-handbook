# `resyn2`

[English](../../en/commands/resyn2.md)

按固定顺序运行十步 AIG 优化，交替平衡逻辑树、重写小片段、重新分解较大的逻辑锥。标准 `abc.rc` 将这串命令定义为脚本别名。

![i10 实测，十步前后的与节点数和逻辑深度](../figures/resyn2.svg)

## 何时用

准备做 FPGA 或标准单元映射时，可以把 `resyn2` 当作一条基准优化流程。它处理普通工作区的网络。若还没转成 AIG，脚本开头的 `balance` 会尝试转换。下面显式运行 [`strash`](strash.md)，方便用相同指标比较优化前后的电路。

## 快速上手

在手册根目录启动 ABC，先输入 `source abc.rc`。下面的第一行会显示当前会话中的脚本展开式。

```abc
alias resyn2
read examples/pilot.blif
strash
print_stats
resyn2
print_stats
cec examples/pilot.blif
```

本例中 `and`（与门数）从 20 降到 19，`lev`（逻辑层数）从 7 降到 4。[`cec`](cec.md) 报告两者等价。其他电路的结果取决于输入结构。

**逐步观察。** 下面展开相同的十步，在第 5 步后额外打印一次统计。即使没有加载别名，也可以运行这组命令。

```abc
read examples/pilot.blif
strash
print_stats
balance
rewrite
refactor
balance
rewrite
print_stats
rewrite -z
balance
refactor -z
rewrite -z
balance
print_stats
cec examples/pilot.blif
```

此例第 5 步和第 10 步的统计相同。即便与门数和层数不变，内部连接也可能改变，其他步骤仍有机会利用新出现的共享结构。

### 对照实验

每格为 **与节点数 / AIG 层数**。第二个实验把第 6、8、9 步的 `-z` 一起去掉，十条命令顺序保持不变。最后一列连续执行两次标准脚本。

| 电路 | `strash` | 去掉三处 `-z` | `resyn2` | 连续两次 |
| --- | --- | --- | --- | --- |
| `pilot` | 20 / 7 | 19 / 4 | 19 / 4 | 19 / 4 |
| `shared` | 5 / 2 | 3 / 2 | 3 / 2 | 3 / 2 |
| `adder8` | 72 / 18 | 56 / 18 | 56 / 18 | 56 / 18 |
| `mux16` | 45 / 8 | 45 / 8 | 45 / 8 | 45 / 8 |
| `i10` | 2675 / 50 | 1921 / 32 | 1829 / 32 | 1804 / 32 |

在 `i10` 上，保留三处 `-z` 最终少了 92 个与节点，深度同为 32。这个差值只能归因于三处设置的合计影响。再跑一轮只少了 25 个节点。若最终目标是 FPGA，还要比较映射结果。`pilot` 的 AIG 少了一个与节点，经 `&if -K 4` 映射却从 7 个 LUT、3 层变为 9 个 LUT、2 层。

**追踪 i10 的十步变化。** 对照组只删除标准步骤中的 `-z`。最右列是同一步的对照组与节点数减去标准组与节点数。

| 步 | 标准步骤 | `resyn2` | 去掉 `-z` | 少用的 AND |
| --- | --- | --- | --- | --- |
| 0 | `strash` | 2675 / 50 | 2675 / 50 | 0 |
| 1 | `balance` | 2396 / 37 | 2396 / 37 | 0 |
| 2 | `rewrite` | 2046 / 36 | 2046 / 36 | 0 |
| 3 | `refactor` | 1989 / 36 | 1989 / 36 | 0 |
| 4 | `balance` | 1981 / 32 | 1981 / 32 | 0 |
| 5 | `rewrite` | 1943 / 32 | 1943 / 32 | 0 |
| 6 | `rewrite -z` | 1872 / 32 | 1936 / 32 | 64 |
| 7 | `balance` | 1868 / 32 | 1933 / 32 | 65 |
| 8 | `refactor -z` | 1861 / 32 | 1926 / 32 | 65 |
| 9 | `rewrite -z` | 1831 / 32 | 1921 / 32 | 90 |
| 10 | `balance` | 1829 / 32 | 1921 / 32 | 92 |

第 6 步之前两组完全一致。第 6 步从同一个起点 1943 出发，普通重写省下 7 个节点，允许零收益替换的重写省下 71 个。两组从这里开始处理不同的网络。因此第 9 步结束时的差距不能直接当成第 9 步单独贡献的收益。

[术语速查](../glossary.md) · [实验方法与输入](../experiments.md)

## 工作原理

### 三种操作怎样配合

| 操作 | 脚本中的位置 | 为什么使用 |
| --- | --- | --- |
| [`balance`](balance.md)（`b`） | 1、4、7、10 | 调整与树的结合顺序，尝试缩短最深路径。 |
| [`rewrite`](rewrite.md)（`rw`、`rwz`） | 2、5、6、9 | 给小片段寻找等价的替代结构，尽量复用已有节点。 |
| [`refactor`](refactor.md)（`rf`、`rfz`） | 3、8 | 把一个节点及其上游逻辑看作一个函数，再尝试不同的因式分解。 |

`rwz` 和 `rfz` 分别展开为 `rewrite -z` 和 `refactor -z`。例如，某次替换引入了一个 `a ∧ b` 节点，节点总数暂时不变。后来另一个输出也需要 `a ∧ b` 时，就可能直接复用它。

### 为什么只重写一次会错过机会

设两个输出分别为 `y = (a ∧ b) ∧ c` 和 `z = (a ∧ c) ∧ d`，四个输入同时到达。当前有四个与节点。若把 `y` 改写为 `(a ∧ c) ∧ b`，两个输出就能共用 `a ∧ c`，整个网络只要三个与节点，深度仍为两层。这里要观察的是**哪个中间结果可以复用**。这是代数说明，三个输入不满足本版 `rewrite` 要求的四叶割，所以不能据此预测是哪一步找到了替换。

一次变换也可能暂时只改变连接。假设原来有三个与节点可删，候选结构正好也要新增三个，净收益就是零。`rewrite -z` 可以在满足其余条件时接受它。下一步的 `balance` 会面对新的扇出关系，能重新组合的与树边界就可能改变。`-z` 仍然允许节省节点，且不会自动解除层级约束。

### 读懂十步实验

- **第 1 到 5 步**。先压低长链，再从小片段和较大的逻辑锥中寻找共享。第 4 步重新平衡，第 5 步重新检查刚形成的局部结构。这里没有开启 `-z`。
- **第 6 到 9 步**。第 6、8、9 步允许零收益替换。要评价这一策略，可以保留十步的先后顺序，只把三处 `-z` 去掉。比较 `resyn` 和 `resyn2` 无法单独说明 `-z` 的作用，因为两条脚本的步骤总数和重构次数也不同。
- **第 10 步**。最后一次 `balance` 处理前面留下的连接关系。它不保证同时减少节点数与层级。记录最终 AIG 后，还要按目标工艺执行映射，并检查等价性。

### 何时换用别的流程

| 你要回答的问题 | 建议的对照及理由 |
|---|---|
| 是否只需把长链压短？ | 先测 `balance`，再测 `resyn2`。当深度相同，比较节点数和运行代价。 |
| 重构有没有额外收益？ | 固定输入，分别执行前两步和前三步，比较 `refactor` 的边际变化。对完整序列的影响还要把后续步骤跑完。 |
| 还值得再跑一轮吗？ | 让第一轮结果再跑一次完整脚本，记录变化。相同统计只说明这两项指标持平，不能证明结构相同或已收敛。 |
| 已进入 GIA 工作区？ | `resyn2` 操作普通网络。先确认当前工作区和端口对应关系。已有 GIA 结构选择时，先比较直接 [&if](gia-if.md) 的结果，避免无意丢失备选实现。 |

## 参数

用法为 `resyn2`。脚本没有独立的选项、位置参数或迭代次数设置。若只想调整某一步，使用上面的展开版本并修改相应命令。

## 易错点

- **想看定义时请用 `alias resyn2`。** `resyn2 -h` 可能已执行前九步，最后才显示 `balance` 的帮助。别名展开器会先执行分号结束的子命令，再把附加参数留给末尾的命令。
- 如果 `alias resyn2` 没有输出，检查启动时是否加载了标准 `abc.rc`。也可在该文件所在目录运行 `source abc.rc`。自行修改 `rw` 等别名也会改变脚本行为。
- 与门数和逻辑层数只描述当前 AIG。若关心 LUT 数或时序，还要在相同映射与约束条件下比较结果。

## 源码与延伸阅读

### 从别名追到三个处理函数

在上游源码中搜索 `Abc_CommandResyn2` 会错过实际路径。先读 `abc.rc` 第 111 行，再沿命令解释器进入每一步。表中 4a 到 4c 是不同分支。

| 步骤 | 函数 | 在这里看什么 |
|---|---|---|
| 1 | [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdApi.c#L193-L217) | 按分号切分命令，进入别名展开，再分派最后一段。 |
| 2 | [`CmdApplyAlias`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375) | 递归展开 b、rw 等短名，立即分派已由分号结束的命令。遇到错误会中止。 |
| 3 | [`CmdCommandDispatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L96-L165) | 查注册表，调用处理函数指针。重复这一步，当前网络依次成为下一步的输入。 |
| 4a | [`Abc_CommandBalance → Abc_NtkBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L214-L249) | 标准与门路径构造平衡结果并替换当前网络。 |
| 4b | [`Abc_CommandRewrite → Abc_NtkRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L893-L974) | 解析选项，将是否允许零收益改写传给核心函数。 |
| 4c | [`Abc_CommandRefactor → Abc_NtkRefactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1007-L1127) | 设置逻辑锥大小与收益条件，执行重构。 |

### 论文与版本

[DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) 解释了共享结构怎样影响改写收益，并把 resyn2 用作综合流程。[官方命令摘要](https://people.eecs.berkeley.edu/~alanmi/abc/abc.htm) 介绍了脚本组合的动机。本页的十步次序取自固定版本的配置文件。


- [`resyn2` 的定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L109-L115) · [`b`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L28) · [`rw`、`rwz`、`rf` 和 `rfz`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L84)
- [别名查询](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572) · [脚本展开与执行顺序](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- [三个基础操作的注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L103-L109) · [首步的自动转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L219-L239)
