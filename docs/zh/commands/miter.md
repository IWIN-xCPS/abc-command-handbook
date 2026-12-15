# `miter`

[English](../../en/commands/miter.md)

把两个电路合成一个差异检测电路，供后续求解器寻找能区分它们的输入。

![共享输入 a=1、b=0 → 与门输出 0、或门输出 1 → 异或得 1，存在差异 · 用 -i 检查蕴含关系时，只有与门输出 1 且或门输出 0 才算违反。不存在这样的输入对。](../figures/miter.svg)

## 何时用

想检查哪些输出不同、验证单向蕴含，或将比较问题交给 [`sat`](sat.md)、[`write_cnf`](write_cnf.md) 时使用。只想直接比较两个组合电路时，可以用 [`cec`](cec.md)。

## 快速上手

```abc
miter examples/flows/and.blif examples/flows/or.blif
print_stats
sat
```

两个电路共用输入 `a,b`，合成后 `i/o = 2/1`。`sat` 返回 `SATISFIABLE`。试把 `10` 代入，与门输出 0，或门输出 1，差异输出为 1。

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
sat
```

这次返回 `UNSATISFIABLE`。与门为 1 时，或门一定为 1。交换文件顺序后，`10` 就能推翻反向蕴含。

## 工作原理

### 构造一个“坏输出”

对齐输入后，ABC 把左右两路逻辑复制进同一张与反相器图（AIG），结构相同的部分可以共享。对第 i 对输出，默认差异位是 `dᵢ = Lᵢ ⊕ Rᵢ`。合并输出 `bad = d₀ ∨ d₁ ∨ …` 表示至少有一对不相等。对组合电路，证明 `bad` 无法为 1 即证明所有输出恒等。

`-i` 把差异位改成 `Lᵢ ∧ ¬Rᵢ`，恰好是蕴含式为假的条件。第二个例子可化成 `a ∧ b ∧ ¬(a ∨ b)`。这要求 `a` 同时为 1 和 0。

### 寄存器边界会改变问题

默认保留两边各自的寄存器。要问从初态出发是否能观察到差异，可将这个时序 miter 交给 [`pdr`](pdr.md)。`-c` 把对应的当前状态当作公共输入，把下一状态也列入比较。此时任意状态都可参与判断，包括运行中到不了的状态。

## 参数

`miter [-P num] [-cimtnh] [file1 [file2]]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `file1 file2` | 自动 | 无文件时比较当前网络与其规格文件，给一个时比较当前网络与该文件，给两个时按从左到右比较。 |
| `-P` | 0 | 每组最多包含的输出对数。0 表示不分组。正数与 `-c` 一起用，避免搭配 `-m`。 |
| `-c` | 关 | 按寄存器边界构建组合 miter。 |
| `-i` | 关 | 检测左侧为 1 且右侧为 0 的情况。 |
| `-m` | 关 | 每对输出单独做异或，覆盖 `-i` 的选择。 |
| `-t` | 关 | 将当前 AIG 的相邻输出两两异或，跳过读文件步骤。 |
| `-n` | 关 | 忽略名称，按位置配对。 |
| `-h` | — | 打印用法。 |

## 易错点

- 命令会用构造结果替换当前网络。若还需原电路，先保存一份。
- 默认可能按名称排序。解读反例前确认输入顺序。只有已核对两侧位置时才用 `-n`。
- `-t` 要求当前已有 AIG 且输出数为偶数。分组路径要求收集的输出对数等于组合输出数，组合不当可能触发断言。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L103) · `abcCec.c`
- [命令入口与选项优先级](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L307-L440) · `abcCec.c`
- [两个操作数的来源](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L1532-L1622) · `abcUtil.c`
- [对齐接口、创建 AIG](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L59-L115) · `abcMiter.c`
- [分组和多输出处理](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMiter.c#L281-L362) · `abcMiter.c`
- [异或与单向蕴含](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L768-L807) · `abcAig.c`
- [已有网络的输出配对](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcNtk.c#L751-L786) · `abcNtk.c`
