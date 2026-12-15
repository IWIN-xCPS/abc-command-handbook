# 学习路线

[English](../en/paths.md)

想知道一段电路怎样从文件变成逻辑图，再把最长路径从 7 层缩到 4 层？先读第 1、3 节。做 FPGA 映射可以跳到第 6 节，想看反例从哪里来，可以直接读第 8、9 节。

每节都有一段命令和结果解读。跟着运行时，在示例目录启动一次新的 ABC 会话。第 2 节会写出 `balanced.blif`，请留意同名文件。

## 1　读入电路，找出最长路径

```abc
read examples/pilot.blif
print_stats
strash
print_stats
print_io
print_level -o
```

[`read`](commands/read.md) 根据文件后缀选择读入方式。先看 [`print_stats`](commands/print_stats.md) 的 `i/o = 10/3` 和 `lat = 0`，说明有十个输入、三个输出，没有寄存器。[`strash`](commands/strash.md) 把局部逻辑函数拆成二输入与节点和反相边，得到与反相图（AIG）。前后的 `nd = 14` 和 `and = 20` 统计对象不同，不能相减计算优化收益。

最后两行分别用 [`print_io`](commands/print_io.md) 打印端口名，用 [`print_level -o`](commands/print_level.md) 打印各个输出的层数。按编号对上 `0=match`、`1=mux`、`2=parity` 和 `0=7 1=5 2=4`，就能定位深度为 7 的 `match`。下一步可试着缩短这条路径。

## 2　把结果交给另一个工具

```abc
read examples/pilot.blif
strash
balance
write_blif balanced.blif
cec examples/pilot.blif balanced.blif
```

[`write_blif`](commands/write_blif.md) 输出文本网络。最后的 [`cec`](commands/cec.md) 比较原文件和新写出的文件，应该报告 `Networks are equivalent`。这一步把导出过程也纳入了检查。按交接要求选择格式。

| 目标 | 怎么做 | 读回时检查什么 |
| --- | --- | --- |
| 检查逻辑表 | 用 [`read_blif`](commands/read_blif.md) 读回 `balanced.blif` | 先看端口和寄存器数，再做功能检查 |
| 交换紧凑的 AIG | 用 [`write_aiger`](commands/write_aiger.md) 的 `-s` 写入符号，再用 [`read_aiger`](commands/read_aiger.md) 读回 | 保留名称可按名比较，仍需确认寄存器初态 |
| 对接结构化 Verilog | 用 [`write_verilog`](commands/write_verilog.md) 导出，再用 [`read_verilog`](commands/read_verilog.md) 读回 | 从示例 `examples/flows/and.v` 入手，先确认语法属于 ABC 支持的子集 |

## 3　让组合逻辑更浅或更小

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

[`balance`](commands/balance.md) 在 `pilot` 上把最长路径从 7 层缩到 4 层，仍用 20 个与节点。末行 [`cec`](commands/cec.md) 将当前网络与原始文件比较。`Networks are equivalent.` 表明两者对所有输入的输出一致。要减少节点，先重新读入同一输入并执行 `strash`，每次只换一种优化方法，同时记录 `and` 和 `lev`。

| 想解决的问题 | 推荐入口 | 观察点 |
| --- | --- | --- |
| 逻辑网中有冗余缓冲或悬空节点 | [`sweep`](commands/sweep.md)、[`cleanup`](commands/cleanup.md) | 可在 `strash` 前清理。对 AIG 执行 `cleanup` 还可能改动端口和名称 |
| 能否用更少节点实现局部逻辑 | [`rewrite`](commands/rewrite.md)、[`drw`](commands/drw.md) | 看 `Gain`。改写一次可能省下多个节点 |
| 能否从局部逻辑中重新提取公因式 | [`refactor`](commands/refactor.md)、[`drf`](commands/drf.md) | 同时看收益和深度。`drf -z -v` 在本例中做了 8 次替换，节点数没变，深度降到 4 |
| 附近是否已经算出了需要的信号 | [`resub`](commands/resub.md) | 示例先用 `balance -d` 允许复制节点，再区分直接复用与新增少量节点 |
| 结构不同的信号是否等价 | [`fraig`](commands/fraig.md)、[`ifraig`](commands/ifraig.md) | 仿真提供候选，再交给 SAT 验证。比较前后规模时统一用 AIG |
| 想看几轮组合优化的累计效果 | [`dc2`](commands/dc2.md) | 用 `dc2 -v` 跟踪各轮，某一步变深后，后面仍可能再变浅 |

## 4　试试一组连续优化

这里的 `resyn2` 是一组命令的简写。先在 ABC 里输入 `source abc.rc`，再运行下面的例子。

```abc
alias resyn2
read examples/pilot.blif
strash
print_stats
resyn2
print_stats
cec examples/pilot.blif
```

首行只查询当前会话加载的别名。[`resyn2`](commands/resyn2.md) 在配套 `abc.rc` 中展开为十步，本例从 20 个与节点、7 层变为 19 个与节点、4 层，最后的等价检查通过。若首行没有列出 `b; rw; rf;` 开头的展开式，先在 ABC 里运行 `source abc.rc`，再从首行重试。

把同一个 `strash` 结果作为每次实验的起点。[`resyn`](commands/resyn.md) 的六步流程得到 20 个与节点、4 层。[`compress2`](commands/compress2.md) 放宽层数约束，得到 19 个与节点、5 层。若最多允许四层，后者就不合适。要观察插入重代换后的效果，换用 [`resyn2rs`](commands/resyn2rs.md) 页面中的八位加法器示例，按相同方法建立基线。

## 5　分清普通网络与 GIA

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
&b
&ps -x
print_stats
&put
print_io
print_stats
```

这里同时使用普通网络和 GIA 两个工作区。[`&get`](commands/gia-get.md) 把普通网络转换到紧凑图工作区 GIA，`-n` 在这里保留端口名。[`&b`](commands/gia-b.md) 平衡 GIA，[`&put`](commands/gia-put.md) 才把结果带回并替换普通网络。最后看 `print_io` 中的三个输出名和 `print_stats` 的 `and = 20`、`lev = 5`。

注意两次 [`&ps -x`](commands/gia-ps.md) 中的 `lev` 从 7 降到 5，但紧接着的 `print_stats` 仍显示 7。前者查看 GIA，后者查看普通网络。两边的结果在 `&put` 之后才一致。换用 [`&dc2`](commands/gia-dc2.md) 可以在 GIA 上做多轮优化。要直接存取 GIA，用 [`&write`](commands/gia-write.md) 和 [`&read`](commands/gia-read.md)，默认交换 AIGER 文件。

## 6　为 FPGA 选查找表

```abc
read examples/pilot.blif
strash
&get
&dch
&if -K 4
&ps
```

`-K 4` 表示每张查找表（LUT）最多接四个输入。[`&dch`](commands/gia-dch.md) 为等价逻辑保留多种结构，[`&if`](commands/gia-if.md) 再挑选覆盖。`&ps` 会打印两个 `lev`。第一行的 5 表示 AIG 深度。评估 LUT 实现要看 `Mapping` 行，本例用了 7 张 LUT、2 层。重新开始，省略 `&dch`，则是 7 张 LUT、3 层。若映射深度最多允许两层，两个方案就有了明确取舍。

在普通工作区做同一对照，可分别运行 [`if`](commands/if.md) 的 `if -K 4` 和先 [`dch`](commands/dch.md) 再 `if -K 4`。映射后的 `nd` 按 LUT 节点计，`lev` 按 LUT 层计。做选择前，先确认目标器件支持所设的输入宽度。

## 7　用标准单元库估算面积与延时

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
print_gates
```

[`read_genlib`](commands/read_genlib.md) 载入教学库，[`map`](commands/map.md) 用库中的门实现逻辑。先看 `print_stats` 中的 `area = 20.00`、`delay = 4.90`，再从 `print_gates` 查成本来源。例如三个 `AND3` 单元每个面积为 2，合计为 6。换成 `map -a` 后面积仍为 20.00，延时变为 5.00。两项读数取决于库模型。

若要回到逻辑网络，[`unmap`](commands/unmap.md) 会解除单元绑定，再执行 `strash` 即可重新优化。若要在 GIA 上映射，沿用同一库，在 `strash` 后执行 `&get -n`、[`&nf`](commands/gia-nf.md)、`&put`，再用 `print_stats` 读取结果。

## 8　从两个电路找到一个反例

```abc
miter examples/flows/and.blif examples/flows/or.blif
print_stats
sat
```

[`miter`](commands/miter.md) 把两份电路接到同一组输入，输出为 1 表示这组输入使两侧结果不同。[`sat`](commands/sat.md) 得到 `SATISFIABLE`。手算 `a=1, b=0`，与门输出 0，或门输出 1，正好使差异输出为 1。把首行改成 `miter -i examples/flows/and.blif examples/flows/or.blif` 会改问“与门为真时，或门能否为假”，答案变为 `UNSATISFIABLE`。单向蕴含成立仍允许两者在别的输入上不同。

只关心组合等价时，可直接用 `cec` 按名对齐，或用 [`&cec`](commands/gia-cec.md) 按位置对齐。先核对两侧接口再解释反例。要让求解器同时尝试逻辑化简，可对单输出目标用 [`prove`](commands/prove.md)。要交给外部求解器，用 [`write_cnf`](commands/write_cnf.md) 导出查询，并记录这个输出为 1 代表什么。

## 9　有寄存器时，先数清检查了几拍

```abc
read examples/flows/bug.blif
strash
bmc -F 3
print_status
```

[`bmc`](commands/bmc.md) 展开第 0、1、2 帧。流水线从 `00` 开始，前两拍 `en=1` 时依次走到 `10`、`11`，坏输出在第 2 帧首次为 1。末行 [`print_status`](commands/print_status.md) 报告 `Status = 0` 和 `Frame = 2`，说明已经找到反例。把上限改成 `bmc -F 2 -v` 后只检查第 0、1 帧，`Status = -1` 表示仍未判定。详细逐帧日志比这个版本末尾多算一帧的摘要更可靠。

要证明任意拍都安全，打开 [`pdr`](commands/pdr.md) 的互锁电路示例，寻找 `Property proved.` 和 `Status = 1`。若任务是比较两个带寄存器的实现从初态开始是否逐拍一致，改看 [`dsec`](commands/dsec.md)。遇到不熟悉的术语可查[术语表](glossary.md)。
