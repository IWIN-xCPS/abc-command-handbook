# `resyn`

[English](../../en/commands/resyn.md)

用 `abc.rc` 中的六步别名交替运行平衡与局部重写，得到一份便于比较的优化基线。

![平衡后重写 → 零收益重写后平衡 → 重复后两步，深度变为 4 · 对 pilot，六步之后仍有 20 个与节点，但深度从 7 降到 4。零收益重写能为下一次平衡暴露新的分组。](../figures/resyn.svg)

## 何时用

若电路既有很深的 AND 链，也可能有重复的小函数，先用 `resyn` 看节点数和深度分别能改善多少。若还想加入重新因式分解，参见 [`resyn2`](resyn2.md)。

## 快速上手

在手册根目录启动 ABC，先输入 `source abc.rc` 加载示例脚本。

```abc
alias resyn
read examples/pilot.blif
strash
print_stats
resyn
print_stats
```

先用 `alias resyn` 核对当前会话里的定义。示例的 `and` 保持 20，`lev` 从 7 降到 4。若只看节点数，会错过这次深度改善。

```abc
read examples/lab/adder8.blif
strash
print_stats
balance
rewrite
rewrite -z
print_stats
balance
rewrite -z
balance
print_stats
```

第二例把别名展开成六个实际步骤，在第三步后加一次统计。8 位加法器从 72 个 AND 降至 65 个，后三步结束时仍是 65，三次测量都是 18 层。

## 工作原理

### 为什么重写后还要再平衡

| 步骤 | 实际操作 | 作用 |
|---|---|---|
| 1–2 | `balance → rewrite` | 缩短串行依赖，再寻找能减少 AND 的局部替换。 |
| 3–4 | `rewrite -z → balance` | 接受零增益重写，再平衡新形成的 AND 树。 |
| 5–6 | `rewrite -z → balance` | 在变化后的结构上再试一轮。 |

例如 `(a ∧ b) ∧ (c ∧ d)` 与 `(a ∧ c) ∧ (b ∧ d)` 都需要 3 个 AND、2 层。没有外部共享时转换只值 0 个节点，`rwz` 允许这类替换。若后续另一片逻辑也需要 `a ∧ c`，则有机会直接复用。每次平衡后，重写可以利用的局部边界也会改变。

前后 `and`、`lev` 都不变，只能说明这两个指标相同。要判断流程后半段对某个目标是否有用，可像第二例一样插入检查点，分别映射两份结果比较。

## 参数

这是 `abc.rc` 定义的别名，没有独立参数。用 `alias resyn` 查看定义。要调整某一步，按例二展开后修改对应的 [`balance`](balance.md) 或 [`rewrite`](rewrite.md)。

## 易错点

- 从普通 AIG 开始，显式执行 [`strash`](strash.md) 便于在同一种表示上测量。若用 `abc -s` 启动，先 `source abc.rc`。
- 请勿用 `resyn -h` 查询定义。别名前面的步骤可能已经执行，额外参数只会传到最后一步。

## 源码与延伸阅读

- [resyn 的六个步骤](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L110)
- [b 的定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L28)
- [rw 和 rwz 的定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L82)
- [按层级重组 AND](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L268-L281)
- [重写默认值和零增益开关](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L893-L967)
- [alias 查询和定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572)
- [多步别名展开和参数转发](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- 算法背景见 [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf)。
