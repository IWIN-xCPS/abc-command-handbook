# `pdr`

[English](../../en/commands/pdr.md)

从初态出发，寻找使坏输出变成 1 的输入序列，或构造一个对任意周期都成立的安全证明。

![连续两拍输入 1，流水线到达坏状态 11，互锁电路停在 10](../figures/pdr.svg)

## 何时用

要验证“两个请求不会同时获准”“错误标志永远不会拉高”一类安全性质时，先把违例条件做成电路输出，再用 [`strash`](strash.md) 建立 AIG。只需找前若干拍的错误可用 [`bmc`](bmc.md)。比较两个时序实现可先看 [`dsec`](dsec.md)。

## 快速上手

```abc
read examples/flows/safe.blif
strash
pdr -v -d -I proof.pla
print_status
```

互锁电路报告 `Invariant F[1]`、`Property proved.` 和 `Status = 1`。证明只需一条涉及两个寄存器的子句。`-d` 要求导出不变式，`-I` 把文件名指定为 `proof.pla`。

```abc
read examples/flows/bug.blif
strash
pdr
print_status
```

流水线电路返回 `Status = 0`。读 `CEX` 后的 `Po = 0` 和 `Frame = 2`，第 0 个输出在第 2 帧被触发。前面的 `Frames = 1` 是求解器的进度字段。

### 对照实验

在加载 `abc.rc` 的新会话中运行 `read examples/flows/bug.blif; strash; bmc -F 2; print_status`。逐行复现时只替换输入文件名和求解命令。两个文件都在 `examples/flows/`。

| 输入 | 命令 | `Status` | 结论 |
| --- | --- | --- | --- |
| `safe.blif` | `pdr` | 1 | 证明安全 |
| `bug.blif` | `pdr` | 0 | 第 2 帧触发 |
| `bug.blif` | `bmc -F 2` | -1 | 未决 |
| `bug.blif` | `bmc -F 3` | 0 | 第 2 帧触发 |

对 `bug.blif` 手算两拍。初始 `qr = 00`，每拍把 `en` 送入 q、旧 q 送入 r。连续给两次 1，得到 `00 → 10 → 11`，第 2 帧首次满足 `bad = q ∧ r`。图中互锁电路也只画了一条轨迹，覆盖所有输入序列的证明来自 PDR。

这次 `bmc -F 2` 日志出现 `No output asserted in 3 frames.`，但 `Status = -1` 表示未决。增加到 `-F 3` 后，`CEX` 中的 `Frame = 2` 与 PDR 一致。若只要复现短反例，可试有界检查。若要证明错误永远不会发生，请检查 PDR 是否给出 `Property proved.`。

## 工作原理

### 用纸笔检验安全证明

两个电路都只有一个输入 `en`，两位状态 `qr` 初值为 `00`，坏输出 `bad = q ∧ r`。在互锁电路中，`q⁺ = en ∧ ¬r`，`r⁺ = ¬en ∧ ¬q`。上标 ⁺ 表示下一拍。

候选不变式为 `J = ¬q ∨ ¬r`，即两位不会同时为 1。只要通过三个检查，就能用数学归纳法覆盖任意长的输入序列。

1. **初态。** `00` 满足 `J`。

2. **保持。** 若下一拍为 `11`，则 `q⁺` 要求 `en=1`，而 `r⁺` 要求 `en=0`，矛盾。因此从任何满足 `J` 的状态出发，下一拍仍满足 `J`。

3. **排除错误。** `J ∧ bad` 无解。

打开第一例的 `proof.pla`。`.ilb q r` 给出位序，`11 1` 标出被排除的状态组合。把该组合 `q ∧ r` 取反，就得到子句 `¬q ∨ ¬r`。把这行当成允许的状态会读反证明。

### 算法怎样找到这条子句

性质导向的可达性分析（PDR，也称 IC3）维护一系列帧 `F₀,F₁,…`。`F₀` 表示初态，`Fᵢ` 用若干子句覆盖至多 i 步可达的状态。覆盖可以偏大，因而从某帧发现一个坏状态时，还需核实它能否从初态到达。

**追问前驱。** 对一个待排除的状态组合 `C`，先问前一帧是否存在一步进入 `C` 的可能。若用 `T(s,u,s′)` 表示状态转移，基本查询是 `Fᵢ₋₁(s) ∧ T(s,u,s′) ∧ C(s′)`。有解就沿前驱继续追问，直到找到一条真实轨迹，或排除其中某步。

**泛化并阻断。** 若能证明该组合无法到达，就尝试删掉一些状态条件，同时保持初态和归纳检查成立。比如额外有位 `z` 时，若 `11` 与 `z` 无关，就能把 `110` 扩大到 `11-`。取反所得的一条短子句同时排除了两个状态。

**向前传播。** 若 `Fᵢ(s) ∧ T(s,u,s′) ∧ ¬J(s′)` 无解，就能把子句 `J` 推进下一帧。相邻两帧描述相同且排除了错误时，便得到归纳不变式。因此 `F[1]` 收敛也能证明任意多拍安全。

### 为什么另一条轨迹到达了错误

第二例改为 `q⁺ = en`、`r⁺ = q`。连续两拍输入 1，状态依次为 `00 → 10 → 11`。第 2 帧第一次看到 `bad=1`。这一帧输入不影响当前的 `bad`。`Status = -1` 则表示未决，例如预算不足时，不能据此宣称安全。

## 参数

`pdr [-M num] [-F num] [-C num] [-D num] [-Q num] [-T num] [-H num] [-G num] [-S num] [-L file] [-I file] [-axrmuyfqipdegjonctksvwzhb]`。布尔开关每出现一次就翻转一次。

初次运行可先用 `-v`，再按需要加 `-T` 控制总时间或 `-d -I file` 导出证明。下表中的时间和冲突上限为 0 时默认不限制。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `-M` | 300 | 触发 SAT 求解器重建的闲置变量数阈值。 |
| `-F` | 10000 | 探索帧数上限，0 不限。 |
| `-C` | 0 | 单次 SAT 查询冲突上限。 |
| `-D` | 0 | 归纳泛化期间的冲突上限。 |
| `-Q` | 0 | 达到指定的证明义务数量后重启，0 不限。 |
| `-T` | 0 | 总时间上限，单位秒。 |
| `-H` | 0 | 配合 `-a`，每个输出的毫秒预算。若 `-T` 为 0，还据此推算总预算。 |
| `-G` | 0 | 距上次找到反例的时间上限，单位秒。 |
| `-S` | 91648253 | SAT 求解器随机种子。 |
| `-L` | 无 | 结果日志文件名。 |
| `-I` | 自动 | 指定 `-d` 的文件名，默认按设计名加 `_inv.pla`。 |
| `-a` | 关 | 找到一个反例后继续处理其他输出。 |
| `-x` | 关 | 在 `-a` 模式下保存多个反例。 |
| `-r` | 关 | 增加一轮泛化尝试。 |
| `-m` | 关 | 一次建立整体 CNF。 |
| `-u` | 关 | 使用新版含未知值 X 的仿真。 |
| `-y` | 关 | 按电路结构给寄存器排序。 |
| `-f` | 关 | 泛化前按代价对寄存器排序。 |
| `-q` | 关 | 只寻找最短反例。 |
| `-i` | 关 | 从中间帧开始推进子句。 |
| `-p` | 关 | 在最后一帧复用证明义务。 |
| `-d` | 关 | 导出不变式。帮助要求初态全零。 |
| `-e` | 开 | 导出时只保留不变式涉及的变量。 |
| `-g` | 关 | 跳过开销大的泛化步骤。 |
| `-j` | 关 | 改用简化的泛化步骤。 |
| `-o` | 开 | 将性质输出用作归纳假设。 |
| `-n` | 开 | 跳过泛化中的 down 步骤。指定一次会启用该步骤。 |
| `-c` | 关 | 在 down 步骤中处理阻碍泛化的反例（CTG）。 |
| `-t` | 关 | 启用抽象。 |
| `-k` | 关 | 使用简化的抽象精化步骤。 |
| `-s` | 关 | 使用 GipSAT。内置帮助建议同时使用 `-f`。 |
| `-v` | 关 | 显示各帧求解进度。 |
| `-w` | 关 | 打印更细的统计信息。 |
| `-z` | 关 | 隐藏已求解输出的报告。 |
| `-b` | 关 | 推进子句时结合阻断。用法首行漏列了此开关。 |
| `-h` | — | 打印用法。 |

## 易错点

- 先确认输出为 1 确实代表错误。若输出是“正常”，应先取反。初态和输入约束也须与要证明的模型一致。
- 仅看到导出文件不能认定证明成功。检查 `Property proved.` 和状态，尤其在设置预算时。
- 批处理模式下，已有确定结果时命令可能跳过。组合 AIG 会临时加一个寄存器，直接问组合问题可用 [`sat`](sat.md)。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L119) · `abcVerify.c`
- [Abc_CommandPdr 的参数与状态处理](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2951-L3194) · `abcVerify.c`
- [Abc_NtkDarPdr 转换 AIG 并检查轨迹](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L3336-L3374) · `abcDar.c`
- [默认参数](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L50-L85) · `pdrCore.c`
- [Pdr_ManSolve 分配预算并导出不变式](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1864-L1908) · `pdrCore.c`
- [Pdr_ManSolveInt 查询坏状态](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1493-L1641) · `pdrCore.c`
- [Pdr_ManBlockCube 处理证明义务](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1347-L1478) · `pdrCore.c`
- [Pdr_ManGeneralize 缩减状态条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L1107-L1192) · `pdrCore.c`
- [Pdr_ManPushClauses 推进子句](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/pdr/pdrCore.c#L207-L298) · `pdrCore.c`

- Aaron Bradley 的 [SAT-Based Model Checking Without Unrolling](https://theory.stanford.edu/~arbrad/papers/IC3.pdf) 给出了 IC3 的帧、归纳子句和收敛条件，可与上面的互锁证明对照。
