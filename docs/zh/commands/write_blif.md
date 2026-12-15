# `write_blif`

[English](../../en/commands/write_blif.md)

把当前网络写成 BLIF 文本，供后续检查、重新读入或交给其他逻辑工具。

![c、d 和 k 的奇偶函数 → 在 .names 下写出各行 → 读回 BLIF 网络 · 在 LUT 示例中，001、010、100、111 都有奇数个 1，分别对应一行输出为 1 的记录。](../figures/write_blif.svg)

## 何时用

要保存优化后的组合逻辑或查看 LUT 映射得到的局部函数时使用。若重点是保存与节点和反相边，参见 [`write_aiger`](write_aiger.md)。标准简写为 `wl`。

## 快速上手

```abc
read examples/pilot.blif
strash
balance
write_blif balanced.blif
cec examples/pilot.blif balanced.blif
```

将平衡后的网络写入 `balanced.blif`。[`cec`](cec.md) 直接比较两份文件，报告 `Networks are equivalent.`。

```abc
read examples/pilot.blif
strash
if -K 4
write_blif lut4.blif
read_blif lut4.blif
print_stats
cec examples/pilot.blif
```

先用 [`if`](if.md) 映射到最多四输入的 LUT，再保存和读回。`nd = 7`、`lev = 3` 描述的是读回后的逻辑网络。最终与原文件比较仍然等价。

## 工作原理

### 一张 LUT 在文件里是什么样

第二例的 `lut4.blif` 中，`.names c d k parity` 后列出 `001`、`010`、`100` 和 `111` 四个输出为 1 的模式，正好覆盖奇数个输入为 1 的情况。BLIF 通过这些行描述逻辑，读者可以直接检查任意一个输入组合。

默认路径将网络转换成临时网表，将未映射的局部函数按需转成积之和（SOP），写出 `.names` 和覆盖表。已映射的标准单元可写成 `.gate` 实例。寄存器通过 `.latch` 记录。

特殊路径可按指定 LUT 结构尝试分解一个节点。例如 `-S 44` 指一个四输入叶 LUT 接一个四输入根 LUT。内部连接占用根的一个输入，最多容纳 `4 + 4 − 1 = 7` 个外部输入。能否分解还取决于函数本身。

## 参数

`write_blif [-S str] [-jah] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | 输出文件，通常为 `.blif`。 |
| `-S` | 无 | 两位或三位结构串，每位为 3 到 6，最后一位是根 LUT 大小。启用特殊写出。 |
| `-j` | 关 | 启用特殊 BLIF 写出路径。 |
| `-a` | 关 | 与 `-S` 合用，为所选 LUT 结构写出层次模型。 |
| `-h` | — | 打印用法。 |

## 易错点

- `-j` 和 `-S` 要求逻辑网络，直接交给它们 `strash` 后的 AIG 可能触发断言。单独指定 `-a` 不会启用层次写出。
- 若文件包含库单元，读回前需准备相同的单元定义。核对功能时使用 [`read_blif`](read_blif.md) 和等价检查，避免依赖内部节点名称。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L155) · `io.c`
- [入口和特殊路径](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2537-L2600) · `io.c`
- [默认网表和 SOP 转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L428-L441) · `ioUtil.c`
- [单元和覆盖表](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBlif.c#L621-L669) · `ioWriteBlif.c`
- [LUT 结构与输入数限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBlif.c#L985-L1026) · `ioWriteBlif.c`
- [特殊写出前置条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBlif.c#L1398-L1414) · `ioWriteBlif.c`

- [Berkeley Logic Interchange Format](https://people.eecs.berkeley.edu/~alanmi/publications/other/blif.pdf) 给出 `.names`、`.gate` 与 `.latch` 的格式。
