# `resub`

[English](../../en/commands/resub.md)

在附近寻找已经算好的信号，用它们直接替代目标节点，或只补少数几个与节点来实现相同功能。

![目标 (a∧b) ∨ (a∧c) → 复用已有 t = b∨c → 只需新增 a∧t · 若 t 已存在，只需新增一个与节点。实际节省多少取决于旧节点中有多少可以删除。](../figures/resub.svg)

## 何时用

多个输出共用一些中间条件时，试试重替代（resubstitution）。[`refactor`](refactor.md) 从局部函数提取公因子，`resub` 则优先寻找电路里可复用的信号。当前网络必须是经过 [`strash`](strash.md) 的 AIG，且不含结构选择（choice）节点。加载 `abc.rc` 后，`rs` 等于 `resub`，`rsz` 等于 `resub -z`。

## 快速上手

两个例子都用 [`balance -d`](balance.md) 生成允许复制逻辑的 AIG，再看 `resub` 能否通过复用信号省回节点。

```abc
read examples/pilot.blif
strash
balance -d
print_stats
resub -v
print_stats
```

先看 `Gain` 和两次 `and` 的差，再看 `lev`。`Used replacements` 只统计直接复用信号的情形，新增一个与门的方案另记在 `Used single ANDs`。

下面只允许用常量或现有信号替代。与上次的 `Gain` 对照，可以了解允许增加一个节点带来了什么变化。

```abc
read examples/pilot.blif
strash
balance -d
print_stats
resub -N 0 -v
print_stats
```

**本例实测。** 两次都从 21 个与节点、4 层开始。默认允许新增一个节点，最终剩下 20 个，深度不变。限定 `-N 0` 后仍有 21 个。允许少量新增节点有时能省下更多旧节点。

## 工作原理

假设目标函数是 `(a ∧ b) ∨ (a ∧ c)`，而附近已经有信号 `t = b ∨ c`。用 `a ∧ t` 就能得到同一结果。这里 `t` 是可复用的候选信号，ABC 称它为 divisor。若旧结构的三个与节点都能删除，新增一个节点后仍净省两个。

ABC 用局部边界上的输入组合模拟候选信号，先尝试常量和直接复用，再按允许新增的节点数尝试组合。默认要求所有输入组合的结果一致。开启有限层的可观测无关项（ODC）计算后，对下游无法观察到的差异可以放宽要求。

### 手算候选的真值表

让 `abc` 从 `000` 到 `111` 按二进制递增排列。假定 `t` 由另一个输出使用，删除原逻辑后仍可用。把每一行的 8 个取值串起来即可比较。

| 信号 | 8 个取值 |
|---|---|
| `a` | `00001111` |
| `t = b ∨ c` | `01110111` |
| 原目标 `(a ∧ b) ∨ (a ∧ c)` | `00000111` |
| 候选 `a ∧ t` | `00000111` |

单独的 `a` 或 `t` 都无法匹配目标。若没有其他可直接匹配的信号，`-N 0` 就会停下。`-N 1` 允许把两行逐位相与，恰好得到目标。若 `t` 依赖于目标本身，使用它会造成组合环，不能作为这种替换的独立输入。

### 三个预算分别限制什么

`-K` 决定要在多少个局部变量上比较。`-N` 决定用现有信号尝试怎样的组合。`-M` 最后检查删除旧节点扣除新增节点后能省多少。搜索先试常量与直接连线，再分阶段试最多 1、2、3 个新节点的特定形式。它没有穷举预算内所有布尔电路。

`-F` 改变需要匹配的输入集合。例如目标 `x` 的唯一用户是 `y = enable ∧ x`，在 `enable = 0` 时 `x` 的变化无法到达 `y`。只有确认其他用户也观察不到差异，并能将条件表达在当前局部边界上，这些输入组合才可忽略。扩大观测范围会增加计算量。

## 参数

`resub [-K n] [-N n] [-M n] [-F n] [-lzvwh]`。数值单独写在参数后面，布尔开关每出现一次就翻转一次。

| 参数 | 默认 | 作用 |
|---|---|---|
| `-K n` | 8 | 割的最大输入数，范围 4–16。越大需要模拟的组合越多。 |
| `-N n` | 1 | 每个候选最多新增 0–3 个节点。0 仍会尝试常量和直接复用。 |
| `-M n` | 1 | 单次替换要求净省的最少节点数，取非负整数。 |
| `-F n` | 0 | 向扇出方向检查的 ODC 层数。0 关闭。启用时使用 1–9，且 `-K` 取 5–15。 |
| `-l` | 层级约束开启 | 指定一次会放宽层级约束，深度可能增加。 |
| `-z` | 关 | 将节省门槛设为 0，覆盖 `-M`。`-M 0` 等效。 |
| `-v` | 关 | 输出候选、替换类型、收益和耗时。 |
| `-w` | 关 | 输出 ODC 计算详情，需启用 `-F`。 |
| `-h` | — | 显示用法。 |

**实验数据导出**。以下参数用于采集二进制问题实例。只有 `-P` 和 `-D` 都大于 0 才会打开文件。

| 参数 | 默认 | 作用 |
|---|---|---|
| `-P n` | 0 | 最多采集 2ⁿ 个实例。 |
| `-D n` | 0 | 每个实例有 2ⁿ 个真值表槽，最后两个记录输出为 0 和 1 的关心集合。帮助建议 4–7。 |
| `-V n` | 8 | 与 `-K` 写入同一个输入上限，最后指定者生效。 |

导出时建议保留默认输入上限 8。避免 `-V 4` 或 `-K 4`，因为[模拟表](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L331-L340)每槽至少存 4 字节，而导出时 4 输入的大小检查按每槽 2 字节计算，启用断言的构建可能中止。

## 易错点

- `-z` 放宽的是接受门槛。这个版本在新增节点数将抵消全部收益之前就停止搜索，所以即使开启也可能没有变化。
- 导出时请在独立目录操作并保留原电路。帮助称导出会跳过重替代，但源码只对实际写入的候选提前返回。满尺寸割或达到导出上限后的节点仍可能被改写。文件名以开始采集时打印的为准。

## 源码与延伸阅读

- [生成割、计算可观察条件与筛选净收益](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L215-L246)
- [Abc_ManResubDivs0 和 Abc_ManResubDivs1 的直接复用与单门尝试](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L1145-L1196)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L73) · [参数与检查](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L637-L828) · [ODC 范围](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcOdc.c#L163-L176)
- [候选收集与模拟](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L1952-L1978) · [分步搜索](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L2006-L2083) · [收益过滤与网络更新](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L233-L260)
- [导出文件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L164-L180) · [实例写入条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L1980-L2004) · [Standardizing Boolean Transforms](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf)
