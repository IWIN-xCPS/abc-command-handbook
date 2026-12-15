# `bmc`

[English](../../en/commands/bmc.md)

把时序电路展开到指定帧数，用 SAT 在这段时间内寻找坏输出。

![第 0 帧 · qr = 00 → 第 1 帧 · qr = 10 → 第 2 帧 · qr = 11 · 示例中 q 接收 en，r 接收上一拍的 q。连续两拍输入一，第 2 帧的 q∧r 就为一。较短前缀未报错不能证明安全。](../figures/bmc.svg)

## 何时用

已知错误可能在复位后的前几拍出现时，先用有界模型检查（BMC）找短反例。需要对任意拍证明安全时，参见 [`pdr`](pdr.md)。

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 2 -v
print_status
```

`Time-frames (2)` 和逐帧日志表明只检查了第 0、1 帧，`Status = -1`。末尾的 `No output asserted in 3 frames` 多算了一帧，下一例就能验证这个差异。

```abc
read examples/flows/bug.blif
strash
bmc -F 3
print_status
```

只多展开一帧就得到 `Status = 0`，`CEX` 的 `Frame = 2` 正是新增的第 3 个采样点。

## 工作原理

### 手算展开结果

示例两位寄存器 `q,r` 初值都是 0，`q⁺ = en`、`r⁺ = q`，输出 `bad = q ∧ r`。把每一拍的 `en` 看作独立变量，依次代入下一拍。

第 0 帧为 `00`，第 1 帧为 `(en₀,0)`。这两帧 `bad` 恒为 0。第 2 帧为 `(en₁,en₀)`，只要头两拍输入都是 1 就能触发错误。

### 为什么会显示 3 帧

`Saig_ManBmcSimple` 静态构造展开后的 AIG，将它编码为 CNF，再把各帧的输出作为 SAT 假设依次测试。正常检查完整个前缀时，它保留的是展开帧数；发现反例时则写入从 0 开始的帧号。外层 `Abc_NtkDarBmc` 在未决消息中仍加 1，因而第一例出现 3。

## 参数

`bmc [-F num] [-N num] [-C num] [-G num] [-D num] [-L file] [-rsvh]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `-F` | 20 | 请求展开的帧数，从第 0 帧开始。 |
| `-N` | 100000 | 展开网络的节点预算，可能缩短实际检查范围。0 关闭该限制。 |
| `-C` | 0 | 每次输出查询的冲突预算。0 不限。 |
| `-G` | 0 | 解析累计冲突预算，静态展开分支未使用。 |
| `-D` | 1000 | 解析节点增量，静态展开分支未使用。 |
| `-L` | 无 | 指定结果日志文件名。 |
| `-r` | 关 | 对展开后的 AIG 做逻辑改写。 |
| `-s` | 关 | 改用 Satoko 求解器。 |
| `-v` | 关 | 列出实际展开规模和逐帧搜索进度。 |
| `-h` | — | 打印用法。 |

## 易错点

- 输入需要带寄存器的 AIG。先确认 `lat` 和复位条件，再看帧号。批处理下，已有确定结果时会跳过。
- `-h` 的首行误列了 `-c`，解析器不接受它。`-G`、`-D` 未列在帮助里，命令行也无法选中会使用它们的旧分支。
- 有限范围内没找到错误不能证明永远安全。节点和冲突预算还可能让求解提前终止。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L113) · `abcVerify.c`
- [参数、前置条件与状态](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1030-L1196) · `abcVerify.c`
- [算法分派和帧数输出](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L2558-L2619) · `abcDar.c`
- [静态展开与 CNF 生成](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcBmc.c#L207-L263) · `bmcBmc.c`
- [输出假设与反例帧号](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/bmc/bmcBmc.c#L292-L368) · `bmcBmc.c`

- [Symbolic Model Checking without BDDs](https://www.cs.cmu.edu/~emc/15-820A/reading/biere99symbolic.pdf) 从有限路径和 SAT 公式解释有界模型检查。
