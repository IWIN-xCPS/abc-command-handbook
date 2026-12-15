# `sweep`

[English](../../en/commands/sweep.md)

清理逻辑网络中的悬空节点，向后级传播常量，消去可绕过的缓冲器和反相器。

![x = a∧0 → 传播常量 x = 0 → y = b∨x 化简为 b · 当 y 可以直接使用 b 时，若 x 再无其他用户，就能删除它。这类化简会沿逻辑网络继续传播。](../figures/sweep.svg)

## 何时用

在 [`read`](read.md) 之后、[`strash`](strash.md) 之前运行 `sweep`（短名 `sw`）。若只想去掉输出用不到的逻辑，试 [`cleanup`](cleanup.md)。若已经转成结构哈希 AIG，想合并功能相同的节点，可用 [`ifraig`](ifraig.md)。

## 快速上手

```abc
read examples/pilot.blif
addbuffs
print_stats
sweep -v
print_stats
```

`addbuffs` 刻意插入缓冲器，让清理效果可见。看逻辑节点数 `nd`，从 47 回到 14，恰好减少 33 个。`cube` 变成 `bdd`，说明节点内部函数的表示也变了。

```abc
read examples/pilot.blif
addbuffs
print_stats
sweep -s -v
print_stats
```

限定到单输入节点后，`nd` 仍从 47 降到 14，日志却说移除了 39 个。`-s` 的计数器在每次重接一个扇入时增加，一个驱动多处的缓冲器可能计入多次。要算节点净变化，用前后 `nd` 相减。

## 工作原理

### 为什么会连锁简化

设 `t = a ∧ 0`，`u = t ∨ b`，`y = u ∧ c`。先把常量传播到 `t`，得到 `t = 0`。再代入 `u`，只剩 `b`。于是 `y` 可直接使用 `b` 和 `c`。一次化简让下一个原有多输入节点变成了单输入节点。

默认路径把各节点的局部函数转成二元决策图（BDD），清理悬空逻辑，去掉函数实际不依赖的输入。随后逐个将常量、缓冲或反相的效果代入扇出节点。新出现的简单节点重新入队，最后再删除无用逻辑。

### 何时只扫单输入节点

`-s` 把局部函数转成 AIG，绕过缓冲器，把反相吸收到用户节点的输入极性里。它跳过直接驱动组合输出的反相器。例二中仍有 `nd = 14`，后面的 `aig = 20` 描述局部函数的代价。整张网络此时仍是逻辑网络。

## 参数

`sweep [-svh]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-s` | 关 | 只处理缓冲器和反相器，切换到局部 AIG 路径。 |
| `-v` | 关 | 报告清理计数。两条路径的计数方式不同。 |
| `-h` | — | 显示用法。 |

## 易错点

- 默认路径依赖编译选项 `ABC_USE_CUDD`。未启用时 `Abc_NtkSweep` 是空实现，即使命令返回成功也应检查统计。
- 清理会改变原网络中的缓冲和命名结构。若后续需要保留这些中间节点，先保留输入副本。

## 源码与延伸阅读

- [短名 sw](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L94)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L107)
- [Abc_CommandSweep 选择两条路径](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L431-L480)
- [CUDD 编译条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L565-L565)
- [Abc_NtkSweep 的传播、计数和无 CUDD 时的实现](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L606-L694)
- [Abc_NtkSweepBufsInvs 逐个修改扇入并计数](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L968-L1018)
