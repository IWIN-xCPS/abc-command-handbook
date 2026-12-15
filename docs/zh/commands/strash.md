# `strash`

[English](../../en/commands/strash.md)

把当前网络的组合逻辑转换成与反相器图（AIG），让输入和极性都相同的与门共享一个节点。

![两个输出何时能共享一个与节点？ ABC 先把输入对排序，再查找已有节点。实心点表示连线相接。空心圈表示对 b 取反，反相后的输入对有不同的键。](../figures/strash.svg)

## 何时用

用 [`read`](read.md) 读入 BLIF 后，如果计划运行 [`rewrite`](rewrite.md)、[`refactor`](refactor.md) 或 [`resub`](resub.md)，先执行 `strash`。它在普通工作区替换当前网络，标准 `abc.rc` 将它缩写为 `st`。

## 快速上手

**观察表示方式的变化。**

```abc
read examples/pilot.blif
print_stats
strash
print_stats
```

先核对 `i/o` 和 `lat` 是否保持一致。示例的 `nd = 14` 表示 14 个逻辑节点，转换后的 `and = 20` 表示 20 个二输入与门。一个逻辑节点可能需要多个与门，所以不能用两数之差估算面积变化。

**验证转换保留了功能。**

```abc
read examples/pilot.blif
strash
cec examples/pilot.blif
```

[`cec`](cec.md) 会把当前 AIG 与从文件重新读入的设计作组合等价检查。预期看到 `Networks are equivalent`。

## 工作原理

AIG 用二输入与门表示逻辑，在连线上标记反相。ABC 从输出回溯，按依赖顺序构造节点。遇到一对输入时，先做局部化简，再将两条边按节点编号排序，连同极性一起查哈希表。若已有匹配节点，就直接复用。

例如，两个输出分别需要 `a ∧ b` 和 `b ∧ a` 时，它们可以共用一个与门。`a ∧ ¬b` 有一条边的极性不同，不能复用这个门。更复杂的布尔等价关系可能需要额外的推理才能发现。

### 手算一张有共享的 AIG

假设三个输出为 `p = a ∧ b`、`q = b ∧ a`、`r = ¬p ∨ c`。使用德摩根律可把最后一个写成 `r = ¬(p ∧ ¬c)`。

| 处理的信号 | 查找或创建的节点 | 累计 AND 数 |
|---|---|---|
| `p` | 创建 `n₁ = a ∧ b`。 | 1 |
| `q` | 排序后与 `n₁` 的两个输入完全相同，直接复用。 | 1 |
| `r` | 创建 `n₂ = n₁ ∧ ¬c`，输出边取反。 | 2 |

三个输出仍各有自己的端口。`p` 和 `q` 共用一根逻辑信号，`r` 上的两处取反都不需要新建 AND。类似地，`x ∧ x` 可以直接接 `x`，`x ∧ ¬x` 可以直接接常量 0。这些局部简化发生在哈希查找之前。

### 结构共享的边界

`(a ∧ b) ∧ c` 和 `a ∧ (b ∧ c)` 有相同真值表，但两个根的直接输入分别是 `(ab, c)` 和 `(a, bc)`。即使它们进入同一个哈希桶，查找仍要逐个比较带极性的实际输入，不能只凭桶号合并。需要改变结合顺序时可试 [`balance`](balance.md)，需要证明不同结构等价时可试 [`ifraig`](ifraig.md)。

本命令将各节点的局部函数连成**整张网络共享的 AIG**。某些逻辑网络的统计里也会出现 `aig`，表示节点内部函数采用 AIG 表示。若下一步要求结构哈希网络，先显式执行 `strash` 并查看 `print_stats` 的 `and` 字段。

## 参数

用法为 `strash [-acrih]`。每个开关指定一次就反转其初始值。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `-a` | 关 | 从逻辑网络转换时，也遍历无法从组合输出回溯到的节点。 |
| `-c` | 开 | 切换转换后的悬空节点清理。指定一次会关闭清理。 |
| `-r` | 关 | 解析器接受此开关，本版本复用已记录子图的代码已被注释。 |
| `-i` | 关 | 反转所有主输出（PO）的极性。会改变输出功能。 |
| `-h` | — | 打印用法。 |

## 易错点

- **想保留悬空逻辑时，单用 `-a` 不够。** 从逻辑网络转换时，`-a` 扩大遍历范围，`-c` 才关闭末尾的清理。帮助里 `-c` 显示的 `all` 与 `DFS` 只是布尔状态的误导性标签。
- **对现有 AIG 再执行会重建网络。** 这条路径忽略 `-a` 和 `-r`，并丢弃 [`dch`](dch.md) 等命令生成的候选结构（choices）。需要这些结构做映射时，直接进入 [`if`](if.md)。
- 普通的功能保持流程请省略 `-i`。可在 [`cec` 的反例](cec.md) 中观察打开它的结果。

## 源码与延伸阅读

- [Abc_NtkStrashPerform 遍历逻辑节点并建立新图](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L413-L443)
- [Abc_AigAndCreate 创建节点并放入哈希表](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L319-L348)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L111) · [选项与主输出反相](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L190-L257)
- [逻辑网络转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L265-L304) · [已有 AIG 的处理](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L49-L80) · [子图记录分支](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcStrash.c#L482-L505)
- [局部化简、输入排序与哈希查找](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L403-L460)
