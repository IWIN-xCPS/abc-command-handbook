# `&b`

[English](../../en/commands/gia-b.md)

重排 GIA 中的逻辑树以缩短深度，默认还会寻找可以共享的子表达式。

![7 层 · 20 个与门 → 重新平衡与树 → 5 层 · 20 个与门 · 在 pilot.blif 上，&ps -x 显示深度减少两层。仅优化延迟的 -d 模式也达到 5 层。](../figures/gia-b.svg)

## 何时用

长串与运算挡住关键路径时，先试 `&b`。只关心深度时对照 `&b -d`。普通当前网络用 [`balance`](balance.md)，准备同时试局部重写和重构时用 [`&dc2`](gia-dc2.md)。

## 快速上手

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
&b
&ps -x
```

[`&ps`](gia-ps.md) 显示与节点数仍为 20，最大深度从 7 降到 5。

```abc
read examples/pilot.blif
strash
&get -n
&b -d
&ps -x
```

只优化延迟也得到 20 个与节点、5 层。本例无需为了深度改变默认策略。

## 工作原理

对四个同时到达的信号，`((a·b)·c)·d` 需要三层，`(a·b)·(c·d)` 只需两层，两种都用三个与节点。实际电路可能有别的输出正在使用 `(a·b)·c`。打散它会失去共享，甚至增加节点。

默认分支为可复用的输入对建立优先队列，反复提取高优先级的公共项并更新候选，再重建图。`-d` 分支递归收集可重新结合的运算，按到达层次重新组合。再加 `-s` 时，收集过程会在多处使用的节点停下。

## 参数

`&b [-N n] [-daslvwh]`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-d` | 关 | 选择延迟优先的递归平衡分支。 |
| `-s` | 关 | 在 `-d` 分支严格控制共享节点的展开。 |
| `-a` | 关 | 使用普通与图，跳过预先识别异或和多路器的步骤。 |
| `-N` | 无限制 | 非负整数，限制默认分支提取公共项的迭代次数。 |
| `-l` | 关 | 帮助未列出。解析后未传给任一平衡器。 |
| `-v` | 关 | 请求详细输出。 |
| `-w` | 关 | 默认分支打印更多公共项细节。 |
| `-h` | — | 显示帮助。 |

## 易错点

- 帮助把 `-N` 称作扇出上限，实际用它限制提取循环。`-N 0` 可跳过提取循环，图仍会重建。
- [`&get`](gia-get.md) 引入的 GIA 会被替换。若目标是 LUT 深度，继续用 [`&if`](gia-if.md) 后再比较映射层数。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L130) · [`Abc_CommandAbc9Balance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2520-L2593)
- [`Gia_ManAreaBalanceStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L1135-L1214) 准备默认分支。
- [`Dam_ManAreaBalanceStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L1063-L1104) 创建候选对并按优先级提取。
- [`Gia_ManBalance_rec / Gia_ManBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L364-L477) 按层次重建逻辑树。
- [`Gia_ManSuperCollectAnd_rec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaBalAig.c#L151-L181) 核对共享节点的停止条件。
