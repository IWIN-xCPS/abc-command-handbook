# `&dc2`

[English](../../en/commands/gia-dc2.md)

在 GIA 上运行多轮平衡、重写和重构，生成一张新的与反图。

![7 层 · 20 个与门 → 平衡、重写与重构 → 4 层 · 20 个与门 · 对 pilot.blif，&ps -x 还显示平均输出深度从 5.33 降到 3.67。](../figures/gia-dc2.svg)

## 何时用

单次 [`&b`](gia-b.md) 只能解决部分深度问题时，用 `&dc2` 尝试改变局部逻辑结构。若要为映射器保留多套等价结构，用 [`&dch`](gia-dch.md)。

## 快速上手

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
&dc2
&ps -x
```

两次 [`&ps`](gia-ps.md) 都得到 20 个与节点，最大深度从 7 降到 4，平均输出深度从 5.33 降到 3.67。

```abc
read examples/pilot.blif
strash
&get -n
&dc2 -l
&ps -x
```

关掉层次更新仍得到 20 个与节点、4 层。若要看到每个阶段的变化，试 `&dc2 -v`。

## 工作原理

命令把 GIA 转为 DAR 优化器处理的 AIG，执行固定流程，再转回 GIA 并转移时序信息。平衡改变结合顺序，重写从小范围内寻找等价实现，重构则尝试重新分解一段逻辑。

例如 `a·b + a·c` 可以重构成 `a·(b+c)`。若两项只在这里使用，图中可省一次运算。若两项都被别处引用，新的实现还要额外建节点。后半程允许零收益替换，先改变结构，让后续步骤有机会复用新出现的子表达式。详细日志中的 `RewriteZ` 和 `RefactorZ` 对应这一阶段。

## 参数

`&dc2 [-lvh]`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-l` | 开 | 切换层次更新。第一次重写固定关闭更新，随后恢复用户选择。 |
| `-v` | 关 | 打印各阶段的名称和图统计。 |
| `-h` | — | 显示帮助。 |

## 易错点

- `-l` 不会取消平衡步骤，也不保证更浅的图。
- 操作会替换当前 GIA。请在 [`&if`](gia-if.md) 或 [`&nf`](gia-nf.md) 之前执行，映射后再比较真实目标。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L127) · [`Abc_CommandAbc9Dc2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2392-L2430)
- [`Gia_ManCompress2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L592-L605) 转换图并传递时序信息。
- [`Dar_ManCompress2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L235-L332) 查看执行顺序、层次开关和零收益轮。

Mishchenko 等人的 [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) 解释怎样将共享逻辑计入替换代价。
