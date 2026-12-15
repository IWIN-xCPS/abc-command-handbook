# `fraig`

[English](../../en/commands/fraig.md)

用早期 FRAIG 算法将逻辑网络或 AIG 转成经过仿真筛选与 SAT 归约的 AIG。

![u = (a∧b) ∨ (a∧¬b) → SAT 检查 u ≠ a → 无解即可复用 a · 仿真提示 u 与 a 可能相同。即使两者结构不同，证明也能排除所有输入下的差异。](../figures/fraig.svg)

## 何时用

适合复现使用 `fraig`（短名 `f`）的旧脚本，或研究结构选择。**该版本帮助明确警告，存在把不可满足的 miter 变成可满足电路的已知问题。** 新流程优先试 [`ifraig`](ifraig.md)，并保留原始输入供 [`cec`](cec.md) 独立检查。

## 快速上手

```abc
read examples/pilot.blif
print_stats
fraig -R 512 -D 512 -C 20
print_stats
```

首例降低仿真和求解预算。命令自动对逻辑网络进行结构哈希，原先的 `nd = 14` 统计逻辑节点，结果的 `and = 20` 统计二输入 AND，两者不能直接相减。比较归约效果时先单独运行 [`strash`](strash.md) 取得 AIG 基线。

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
print_stats
fraig -v
print_stats
sat
```

让平衡后的网络和原文件进入 `miter`，只要任意对应输出不同就产生 1。此例从 32 个 AND 降到 0，随后 `sat` 报告 `UNSATISFIABLE`。这是对归约后电路的检查。上游警告仍适用。

## 工作原理

### 从结构相同到功能相同

先用两个带极性的扇入查找相同结构，未命中时再按仿真结果寻找功能候选。例如 `(a ∧ b) ∨ (a ∧ ¬b)` 的根结构和输入 `a` 不同，但展开后可写成 `a ∧ (b ∨ ¬b) = a`。若仿真将它们放到同一组，SAT 就可以尝试排除使二者不同的输入。

`-R` 决定初始随机样本数。若 SAT 找到反例，动态样本区可接纳新的区分向量，帮助后续节点避开无效的等价假设。增加 `-D` 扩充这一区域。增大 `-C` 则允许单个 SAT 问题做更多搜索。

### 何时保留两种实现

如果下一步映射希望在多种结构间选取切分，`-c` 可以把已证等价的不同实现作为选择保留下来。此时节点数可能包含备选逻辑。部分优化命令要求普通 AIG，使用前要核对其输入条件。

## 参数

`fraig [-R n] [-D n] [-C n] [-rscptvaeh]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-R` | 2048 | 随机仿真向量数量，内部限制到 128–32768。 |
| `-D` | 2048 | 动态仿真向量容量，内部限制到 128–32768。 |
| `-C` | 100 | 每个 SAT 问题的回溯预算，命令行只接受非负值。 |
| `-r` | 开 | 启用功能归约。关闭后两个向量预算都设为 128。 |
| `-s` | 开 | 也检查仿真看似常量的稀疏函数。 |
| `-c` | 关 | 为同一函数保留多种实现，构成结构选择。 |
| `-p` | 关 | 尝试证明 miter 输出。 |
| `-t` | 关 | 测量分区归约时间，返回运行前网络的副本。 |
| `-v` | 关 | 打印仿真与求解统计。 |
| `-a` | 关 | 遍历所有节点。默认从输出做深度优先遍历。 |
| `-e` | 关 | 使用外部无关条件（EXDC）。无 EXDC 时警告并回退。 |
| `-h` | — | 显示用法。 |

`-e` 在用法摘要中缺失，解析器实际支持。实现假设各主输出共用同一外部无关条件，并使用 EXDC 网络的第一个输出。只有设计确实满足这一假设时才启用。

## 易错点

- `-t` 会丢弃各分区的临时结果。若需要保留分区处理后的 AIG，参见 [`ifraig -P`](ifraig.md)。
- 帮助中可显示无限回溯的内部值，但命令行会拒绝 `-C -1`。不要把资源耗尽或局部 `Proof` 计数解释成全电路的证明。

## 源码与延伸阅读

- [短名 f](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L35)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L105)
- [Abc_CommandFraig 的选项、输入转换及已知问题警告](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L822-L989)
- [Fraig_ManCreate 限制仿真规模](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fraig/fraigMan.c#L181-L222)
- [Abc_NtkFraig 和 Abc_NtkToFraig 的归约路径](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcFraig.c#L58-L149)
- [结构哈希、功能查找和 SAT 检查](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fraig/fraigCanon.c#L134-L208)
- [EXDC 输出的共同假设](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcFraig.c#L155-L197)
- [Abc_NtkFraigPartitionedTime 计时并丢弃分区结果](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPart.c#L1168-L1205)
- 算法背景见 [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf)。
