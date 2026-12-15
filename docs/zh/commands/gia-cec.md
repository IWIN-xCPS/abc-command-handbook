# `&cec`

[English](../../en/commands/gia-cec.md)

在 ABC9 中按位置对齐接口，检查两个电路的组合功能是否相等。

![按位置配对端口 → 寻找输出不等的输入 → 判定结果或反例 · 对与门和或门，输入 (1, 0) 得到 0 和 1。找到这一组输入即可否定等价性。](../figures/gia-cec.svg)

## 何时用

已有 `&` 工作区中的 GIA，或想直接比较两个 AIGER 或受支持的 HDL 文件时使用。若端口顺序改变而名称保留，先考虑默认按名称配对的 [`cec`](cec.md)。

## 快速上手

```abc
read examples/pilot.blif
strash
write_aiger -s before.aig
balance
&get
&cec before.aig
```

[`balance`](balance.md) 更新普通工作区的网络，`&get` 将结果复制到 GIA。`&cec` 用它和之前保存的 `before.aig` 比较，得到 `Networks are equivalent.`。

```abc
read examples/flows/and.blif
strash
write_aiger and.aig
read examples/flows/or.blif
strash
write_aiger or.aig
&cec and.aig or.aig
```

传入两个文件即可直接比较。观察 `Disproved` 后的输出编号 0 和 `NOT EQUIVALENT`。输入 `a=1,b=0` 时，与门输出 0，或门输出 1。

## 工作原理

### 配对、化简、求解

两边的输入、输出、寄存器数量必须分别一致。ABC 在验证副本中展开原生异或与多路选择器，再用 `Gia_ManMiter` 把对应输出放在一起。默认 `Cec_ManVerifyInt` 先检查全零输入等简单情形，再用 SAT 扫描合并已证等价的内部节点，必要时继续处理未决部分。

这里比较的是每个位置的组合逻辑。两边的第一个输入即使叫不同名字，也被视作同一位。若一边按 `a,b` 排列而另一边按 `b,a` 排列，`a ∧ ¬b` 就会和 `b ∧ ¬a` 比较。

### 读懂小电路的反例

第二例只有两个输入，却可能打印 `6'h22`。在这条两电路路径中，组合输入少于 6 个时，验证副本会补足到 6 个。先按原始端口顺序核对实际用到的位，不能从报告的字宽推断原电路端口数。

## 参数

`&cec [-C num] [-T num] [-M str] [-A kind] [-D str] [-B str] [-I str] [-F file] [-nmdbasxytvwh] [file1 [file2]]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `file1 file2` | 自动 | 无文件时用当前 GIA 和规格路径，一个时用当前 GIA 和文件，两个时比较文件。 |
| `-C` | 1000 | 单节点 SAT 冲突预算。 |
| `-T` | 0 | 近似时间上限，单位秒。0 不限。 |
| `-M` | 自动 | 指定 HDL 顶层模块。 |
| `-A` | 无 | 抽象推断出的 `mem` 或 `mul` 运算，可重复。 |
| `-D` | 无 | 定义 HDL 宏，可重复。 |
| `-B` | 无 | 将指定模块作为抽象边界，可重复。 |
| `-I` | 无 | 按精确的顶层或相对实例路径抽象，可重复。 |
| `-F` | 无 | 为每个 HDL 操作数加入同一份附加文件。多顶层时配合 `-M`。 |
| `-n` | 关 | 使用直接 SAT 检查。 |
| `-m` | 关 | 检查当前 GIA 中已有的 miter。此时不接受文件参数。 |
| `-d` | 关 | 配合 `-m`，将偶数个输出视作成对的左右结果。 |
| `-b` | 关 | 使用已保存的 GIA 作为规格。 |
| `-a` | 关 | 双电路路径将验证用 miter 写入 `cec_miter.aig`。 |
| `-s` | 关 | 减少结果报告。 |
| `-x` | 关 | 选择 Cec4 扫描路径。 |
| `-y` | 关 | 选择 Cec5 扫描路径。 |
| `-t` | 关 | 启用仿真比较。双电路路径限制为 40 个组合输入，也可为当前 GIA 指定一个 `.truth` 文件。 |
| `-v` | 关 | 显示详细过程。 |
| `-w` | 关 | 打印求解器统计。 |
| `-h` | — | 打印用法。 |

## 易错点

- `-n` 选择求解策略。端口始终按位置配对。普通工作区的修改需用 `&get` 同步。
- 寄存器作为组合边界处理。重定时后若要比较可达状态下的逐拍行为，请用 [`dsec`](dsec.md)。
- 抽象后只在边界输出对齐的假设下得到结论。被移除模块的内部功能仍需单独验证。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L120) · `abcCec.c`
- [参数与 HDL 抽象](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2490-L2621) · `abcCec.c`
- [当前 GIA 中已有的 miter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2638-L2737) · `abcCec.c`
- [输入来源与接口检查](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2755-L2899) · `abcCec.c`
- [补位、构造与求解器选择](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L2904-L3009) · `abcCec.c`
- [默认验证流程](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/cec/cecCec.c#L431-L575) · `cecCec.c`

- [Improvements to Combinational Equivalence Checking](https://people.eecs.berkeley.edu/~alanmi/publications/2006/iccad06_cec.pdf) 介绍仿真和 SAT 扫描在组合等价检查中的分工。
