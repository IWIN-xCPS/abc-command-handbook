# `write_aiger`

[English](../../en/commands/write_aiger.md)

将普通工作区的 AIG 写成二进制 AIGER，可选择保留端口名。

![平衡后的 AIG → 用 -s 写入符号 → optimized.aig · 保留端口名后，cec 能按名称与原始 BLIF 对齐输入和输出。](../figures/write_aiger.svg)

## 何时用

要保存 [`strash`](strash.md) 或优化后的电路，用 `write_aiger`。后续若要按名比较原文件，优先加 `-s`。标准简写为 `wa`。

## 快速上手

```abc
read examples/pilot.blif
strash
balance
write_aiger -s optimized.aig
cec examples/pilot.blif optimized.aig
```

`-s` 写入符号表。[`cec`](cec.md) 可以直接按名称比较 `optimized.aig` 和原 BLIF，结果等价。

```abc
read examples/pilot.blif
strash
write_aiger unnamed.aig
read_aiger unnamed.aig
print_stats
cec -n examples/pilot.blif
```

默认写出省略名称。[`read_aiger`](read_aiger.md) 读回后仍有 `and = 20`。本例已知两边端口顺序一致，所以用 `cec -n` 按位置比较，得到等价结论。

## 工作原理

### 图和名字怎样分开保存

写出器给输入、寄存器输出、与节点依次编号，反相由文字的最低位记录。对每个与门，先写自身文字与较大输入文字的差，再写两输入文字之差。例如输出文字 6 的与门接文字 4 和 2，编码的两个差值均为 2。

图的连接只依赖编号。名称是额外的符号记录，因此不写名称也能还原逻辑。普通路径还会区分寄存器初值 0、1 和未指定。

## 参数

`write_aiger [-scuqvh] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | 目标文件路径，通常以 `.aig` 结尾。 |
| `-s` | 关 | 写入输入输出等符号名称。 |
| `-c` | 关 | 使用 ABC 紧凑格式 `aig2`。 |
| `-u` | 关 | 生成规范化的图副本后写出，同时关闭 `-s`、`-c`、`-q`。 |
| `-q` | 关 | 通过 ABC9 的 `q` 扩展保存等价结构选择。 |
| `-v` | 关 | 将详细输出开关传给 `-u` 的规范化过程。 |
| `-h` | — | 打印用法。 |

## 易错点

- 输入必须已经是 AIG。若 [`if`](if.md) 已把网络映射到 LUT，想保留原 LUT 边界可用 [`write_blif`](write_blif.md)。
- 紧凑格式要求寄存器初值全为 0。交给其他工具时先检查对 `aig2` 和 `q` 的支持。
- 名称丢失导致的配对失败不代表功能不同。核实输入、输出和寄存器的顺序后再按位置比较。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L151) · `io.c`
- [前置条件与规范化](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2299-L2382) · `io.c`
- [选项覆盖、编号与文件头](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteAiger.c#L767-L850) · `ioWriteAiger.c`
- [初值、文字与差值](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteAiger.c#L853-L954) · `ioWriteAiger.c`
- [符号和选择扩展](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteAiger.c#L955-L992) · `ioWriteAiger.c`

- [The AIGER And-Inverter Graph (AIG) Format](https://fmv.jku.at/papers/Biere-FMV-TR-07-1.pdf) 给出标准二进制格式的编码示例。
