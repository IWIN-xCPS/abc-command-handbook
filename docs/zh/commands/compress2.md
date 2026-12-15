# `compress2`

[English](../../en/commands/compress2.md)

按 `resyn2` 的顺序执行十轮组合优化，每轮都用 `-l` 放宽层级要求，为减少 AND 数提供更多选择。

![先做 b → rw → rf → 再做 b → rw → rwz → 最后 b→rfz→rwz→b · 图中每一步都带 -l，放宽层级约束。对照与节点数和深度，才能看出两者的取舍。](../figures/compress2.svg)

## 何时用

当目标偏向 AIG 规模且允许增加深度时，将 `compress2` 与 [`resyn2`](resyn2.md) 并排比较。若深度预算严格，先试后者。两种脚本都需要加载 `abc.rc`。

## 快速上手

在手册根目录启动 ABC，先输入 `source abc.rc` 加载示例脚本。

```abc
read examples/pilot.blif
strash
print_stats
compress2
print_stats
```

示例从 20 个 AND、7 层变为 19 个 AND、5 层。即使放宽层级要求，深度仍可能比输入小。

```abc
read examples/pilot.blif
strash
resyn2
print_stats
read examples/pilot.blif
strash
compress2
print_stats
```

两次优化之间重新读取输入。`resyn2` 给出 19 个 AND、4 层，`compress2` 给出 19 个 AND、5 层。若只比较本例两个 AIG 的规模和深度，优先选 `resyn2`。

## 工作原理

### 十步中哪些决定发生了变化

第一段依次是 `b -l → rw -l → rf -l → b -l`。第二段依次是 `rw -l → rwz -l → b -l → rfz -l → rwz -l → b -l`。每一步和 `resyn2` 相同位置的区别就是多一个 `-l`。

| 作用位置 | 加入 `-l` 后的行为 |
|---|---|
| [`balance`](balance.md)，第 1、4、7、10 步 | 扩大可配对的信号范围，优先寻找可复用的 AND 时可以选择较晚到达的伙伴。 |
| [`rewrite`](rewrite.md)，第 2、5、6、9 步 | 评估库候选时放宽所需层级。第 6、9 步的 `rwz` 还允许零增益。 |
| [`refactor`](refactor.md)，第 3、8 步 | 新分解不再受原来的所需层级限制。第 8 步的 `rfz` 也允许零增益。 |

假设原根最多允许到第 4 层，一个可复用已有节点的替换能净省 1 个 AND，却要到第 5 层才能产生结果。启用层级约束会把它排除，放宽后它才有机会胜出。例二也说明，增加局部选择不保证最终会省下更多节点。

## 参数

该脚本别名没有自己的选项。用 `alias compress2` 查看本地定义。需要改变某一阶段时展开对应步骤，不要在别名后追加开关。

## 易错点

- `-l` 是切换开关。这里三条底层命令默认重视层级，而 [`drw`](drw.md)、[`drf`](drf.md) 默认关闭层级约束。
- [`dc2`](dc2.md) 的内部函数也叫 `Dar_ManCompress2`，但执行的阶段和参数不同。AIG 节点减少后仍应检查目标实现的面积和时序。

## 源码与延伸阅读

- [对照 resyn2 与 compress2 的逐步定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L110-L115)
- [b 的定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L28)
- [rw、rwz、rf 与 rfz 的定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L84)
- [平衡时选择共享的候选范围](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L268-L281)
- [重写时的层级上限](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L75-L81)
- [重新因式分解中的层级与零增益](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L162-L172)
- [alias 查询和定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572)
- [多步别名展开和参数转发](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- 算法背景见 [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf)。
