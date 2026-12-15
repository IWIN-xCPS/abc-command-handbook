# 对照实验

[English](../en/experiments.md)

同一个电路，换一条命令会怎样？先选 `shared`，看看 `rewrite` 怎样把 5 个与节点减到 3 个。再换一个电路，观察相同的优化还能省下多少节点。

## 先选一个问题

要看节点数为什么下降，从 `shared` 上的 [`rewrite`](commands/rewrite.md) 开始。要选定四输入 LUT 的方案，比较 [`if`](commands/if.md) 和 [`&if`](commands/gia-if.md)。要知道面积减少是否会拖慢电路，读 [`map`](commands/map.md) 的两列估算值。要排查反例，先确认 [`cec`](commands/cec.md) 如何对齐端口，再看 [`sat`](commands/sat.md) 或 [`pdr`](commands/pdr.md) 具体在检查什么。第一次使用 ABC 可先读[学习路线](paths.md)。

## 跟着试一次

在 `shared` 上跑一次重写。先猜一猜，省下两个与节点后，最长路径也会变短吗？

```abc
source abc.rc
read examples/lab/shared.blif
strash
print_stats
rewrite -v
print_stats
cec examples/lab/shared.blif
```

先看起点是否为 5 个与节点、2 层，再核对 `Total subgraphs = 15`、`Nodes rewritten = 1` 和 `Gain = 2`。这表示考察了 15 个子图，改写一处，最终只剩 3 个与节点，深度仍为 2。最后还应看到等价结论。

## 把节点收益和深度分开看

**平衡与重写。** 对 `i10`，结构哈希后有 2675 个与节点、50 层。[`balance`](commands/balance.md) 得到 2396 个与节点、37 层。允许复制的 `balance -d` 得到 3153 个与节点、36 层。若最多允许 37 层，默认平衡就能达标，并比允许复制少用 757 个与节点。

**脚本对照。** 在 [`resyn2`](commands/resyn2.md) 的 `trace` 和 `nozero` 两条记录中，第 0 步都是 `strash`，第 6、8、9 步是否允许零收益替换是唯一区别。`i10` 最终为 1829 对 1921 个与节点，都有 32 层。少掉的 92 个节点是三处设置的合计影响。要定位两条轨迹何时分开，找第一个不同的中间读数。

## 在相同映射目标下选方案

以下固定 `i10` 和四输入 LUT，各格为 **LUT 数 / LUT 层数**。先在同一行横向比较，再看更换工作区和映射器的影响。

| 工作区与映射器 | 直接映射 | 面积优先 `-a` | 先保留备选结构 |
| --- | --- | --- | --- |
| 普通网络 `if` | 862 / 17 | 842 / 26 | 753 / 12 |
| GIA `&if` | 851 / 17 | 831 / 26 | 742 / 12 |

普通网络先用 [`dch`](commands/dch.md) 生成备选，GIA 先用 [`&dch`](commands/gia-dch.md)。两条直接路径改用面积优先后都节省 20 个 LUT，代价都是多 9 层。若深度上限为 17 层，两条面积优先路径都超限。普通网络看映射后的 `nd` 和 `lev`，GIA 看 `Mapping` 行的 `lut` 和 `lev`。底层 AIG 的 `lev` 另有含义。

**标准单元。** `mux16` 在教学库下从 `map` 换到 `map -a`，面积从 42.50 降到 38.50，延时从 5.70 升到 6.00。即使逻辑层数从 7 降到 4，选用的门和引脚延时也会影响结果。这些估算值只适合在同一库模型中比较。

## 读懂三个不同的验证问题

**两个设计是否等价。** 普通网络与原文件按名称比较。GIA 组用 [`&put`](commands/gia-put.md) 回转后执行 `cec -n`，要求端口顺序保持一致，覆盖的是回转后的逻辑功能。三组不等价中，两组用不同方式比较与门和或门，另一组把 `left` 和 `swapped` 按位置配对。二者都实现 `a ∧ ¬b`，但输入声明顺序相反。按位置喂入 `1 0` 会得到 1 和 0，按名称对齐则等价。

**指定输出能否为 1。** SAT 组的与门、异或门和差异电路可满足，常量零和单向蕴含的违例条件不可满足。特别留意数据中名为 `identical` 的记录，实际命令是 `miter -i and.blif or.blif`。它只检查能否出现与门为真而或门为假。应根据脚本解释这个结果，不能据此认定两个门等价。

**坏状态能否从初态到达。** 在 `bug.blif` 上，[`bmc`](commands/bmc.md) 的 `-F 2` 只查第 0、1 帧，得到 `Status = -1`。`-F 3` 多查一帧，和 `pdr` 一样在第 2 帧找到反例，`Status = 0`。在 `safe.blif` 上，`pdr` 给出 `Property proved.` 和 `Status = 1`。短时间内没有反例与证明所有时刻安全的结论要分开记录。

## 从表格追到原始日志

四个文件都在 `data/evidence/`。`measurements.csv` 有 205 行数据，其中十条脚本轨迹各占 11 行，另有 95 行单次读数。`tutorials.csv` 有 64 行数据，每次运行一行。选定数据表后，用 `design` 和 `case` 到对应 JSON 查 `script`、`output` 和 `verdict`。`experiments.json` 还保存该组输入文件的 SHA-256。

空字段表示没有记录该指标。计时可能随机器和运行情况变化。做流程选择时可用自己的电路重测，再按相同目标对比。[术语表](glossary.md) 解释常用指标。

## 两套数据分别测了什么

| 记录 | 运行数 | 对照内容 |
| --- | --- | --- |
| `experiments.json` | 105 | 五个组合电路各跑 10 组 AIG 优化和 10 组 GIA 映射，另用四个两输入电路做 5 组 `cec` |
| `tutorials.json` | 64 | 同一批组合电路各跑 4 组平衡、5 组普通网络 LUT 映射和 2 组标准单元映射，另有 5 组 SAT 和 4 组时序实验 |

五个组合电路中，`pilot` 包含与链、多路选择和奇校验，`shared` 有可供复用的子表达式，`adder8` 是八位行波进位加法器，`mux16` 是十六选一多路器，`i10` 是上游附带的较大电路。两套实验各自运行基线。同一个电路可测多次，169 是运行数。

**直接使用原始日志时。** JSON 里的 `script` 保留采集时的短文件名，例如 `read shared.blif`。若要逐字重放，另建空目录，将 `abc.rc` 与该次运行需要的文件放在同一层。若沿用手册目录，按下表将短文件名换成对应路径。离线阅读器的复制功能已做路径替换。

| 脚本里的文件 | 去哪里取 |
| --- | --- |
| `pilot.blif` | `examples/pilot.blif` |
| `shared.blif`、`adder8.blif`、`mux16.blif`、`and2.blif`、`or2.blif`、`left.blif`、`swapped.blif` | `examples/lab/` |
| `and.blif`、`or.blif`、`safe.blif`、`bug.blif` | `examples/flows/` |
| `teaching.genlib` | `examples/mapping/` |
| `i10.aig` | 该版本 ABC 源码根目录的 [i10.aig](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/i10.aig) |
