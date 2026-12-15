# `ifraig`

[English](../../en/commands/ifraig.md)

在结构哈希 AIG 上用仿真筛选可能等价的节点，再用 SAT 证明哪些信号可以合并。

![仿真结果相同 → 用 SAT 搜索差异 → 用反例拆分候选类 · 当 a = 0 时，a∧(b∨c) 与 a∧b 相同。输入 101 能区分二者。只有证明不存在差异才可以合并。](../figures/ifraig.svg)

## 何时用

若 [`strash`](strash.md) 后仍有不同结构计算相同函数，试 `ifraig`。只想确认两份组合设计是否等价时，直接用 [`cec`](cec.md)。`ifraig` 会把当前网络替换为化简结果。

## 快速上手

```abc
read examples/lab/adder8.blif
strash
print_stats
ifraig -P 3 -C 100 -L 8
print_stats
```

加法器有 9 个输出。按每 3 个一组做分区检查，并把检查层级限制到 8。两次均为 72 个 AND、18 层。这只说明本次没有净节省。

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
print_stats
ifraig -C 100 -v
print_stats
sat
```

第二例在整图上处理一个专门构造的比较电路。`miter` 比较平衡后的网络与原文件，只要存在任一输出不同就输出 1。此例从 32 个 AND、10 层化简到 0 个 AND、0 层。最后 `sat` 给出 `UNSATISFIABLE`，说明化简后的差异输出无法为 1。

## 工作原理

### 用反例区分猜想和证明

设 `u = a ∧ (b ∨ c)`，`v = (a ∧ b) ∨ (a ∧ c)`。根节点的扇入不同，结构哈希无法直接合并。仿真记录各节点对同一批输入的响应，将可能相同或互补的信号归为一类。

只看 `a = 0` 的样本，`u`、`v`、`w = a ∧ b` 都是 0。求解器若找到 `(a,b,c) = (1,0,1)`，就能将 `w` 从这一组分开，反例还可以用于其他节点的重仿真。对 `u` 和 `v`，两种不一致情形都不可满足，才可把一个接到另一个的代表上。预算耗尽且未证明时保留各自实现。

### 分区会改变哪些比较

`-P 0` 在整图上运行 Ivy。正数 `-P` 让另一条路径按输出分组，在各组的逻辑锥内分别运行 `Fra_FraigChoice`，再把已证的代表关系带回原图。因此从未同时进入一个分区的两个节点可能错过直接比较。

## 参数

`ifraig [-P n] [-C n] [-L n] [-spvh]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-P` | 0 | 按输出分区的大小。0 使用整图 Ivy 路径，正数切换到分区实现。 |
| `-C` | 100 | 节点等价检查的 SAT 冲突预算，接受非负整数。 |
| `-L` | 0 | 分区模式下检查的节点层级上限，0 不限。 |
| `-s` | 开 | 整图模式下也检查仿真看似常量的稀疏函数。 |
| `-p` | 关 | 整图模式下额外尝试证明 miter 输出。 |
| `-v` | 关 | 打印当前后端的进度或统计。 |
| `-h` | — | 显示用法。 |

`-L` 只传给分区路径，`-s` 和 `-p` 只传给整图路径。解析器可以接受组合，两个后端实际收到的参数不同。

## 易错点

- `and = 0` 也可能表示直连输入或常量 1。要确认比较电路恒为 0，请检查求解结论。
- `Proof` 是局部证明的计数。需要对原始设计给出等价性结论时，保留两份输入独立运行 [`cec`](cec.md)。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L102)
- [Abc_CommandIFraig 按分区大小分派参数](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L503-L609)
- [Abc_NtkIvyFraig 配置整图求解](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIvy.c#L460-L489)
- [Ivy_FraigPerform 组织仿真和扫描](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L451-L466)
- [Ivy_FraigSweep 重建网络并可选处理 miter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L1968-L1997)
- [等价类代表、合并和反例重仿真](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L2032-L2066)
- [Ivy_FraigNodesAreEquiv 的 SAT 预算与差异查询](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L2099-L2202)
- [Abc_NtkDarFraigPart 配置分区处理](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1685-L1696)
- [Aig_ManFraigPartitioned 分组输出并合并代表关系](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/aig/aigPart.c#L1379-L1433)
- 算法背景见 [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf)。
