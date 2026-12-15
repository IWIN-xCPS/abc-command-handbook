# `write_verilog`

[English](../../en/commands/write_verilog.md)

把当前网络导出为 Verilog，可以输出逻辑表达式、映射单元或给定宽度的 LUT 实例。

![当前网络 → 选择 Verilog 表示 → 表达式、单元或 LUT · 执行 if -K 4 后，用 write_verilog -K 4 输出四输入 LUT 实例。写出后当前网络保留。](../figures/write_verilog.svg)

## 何时用

想交给 HDL 工具检查网表，或要查看每个 LUT 的真值表和接线时使用。普通表达式选默认写法，明确要求 LUT 实例时使用 `-K`。标准简写为 `wv`。

## 快速上手

```abc
read examples/pilot.blif
strash
write_verilog network.v
read_verilog network.v
cec examples/pilot.blif
```

用 [`read_verilog`](read_verilog.md) 读回普通输出，[`cec`](cec.md) 在结构哈希后确认它与原 BLIF 等价。

```abc
read examples/pilot.blif
strash
if -K 4
write_verilog -K 4 lut.v
print_stats
```

[`if -K 4`](if.md) 选择四输入 LUT 覆盖，`write_verilog -K 4` 按四输入实例写出。`print_stats` 显示内存网络有 7 个节点、3 层。打开 `lut.v` 可找到 7 个 `lut4` 实例。

## 工作原理

### 手读一张 LUT 真值表

第二例的模块用 `assign out = TT[in]` 查询真值表。四位地址有 16 种组合，因此参数 `TT` 是 16 位。驱动 `parity` 的实例使用 `16'h9696`，输入按 `{1'b0,k,d,c}` 拼接。

例如 `k,d,c=0,1,1`，地址为 3，查询最低十六进制数字 6（二进制 0110）的第 3 位，得到 0。若只让 `c=1`，地址变成 1，输出为 1。这个 LUT 计算奇校验。

常规写出会先生成临时网表，按需把局部函数转成 AIG 表达式。LUT 路径先检查每个节点的输入数是否超过指定宽度，再生成模块和实例。

## 参数

`write_verilog [-K num] [-famnh] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | 输出 Verilog 文件路径。 |
| `-K` | 无 | 用 K 输入的 LUT 实例表示节点，K 为 2 到 6。 |
| `-f` | 关 | 使用固定格式，强制将 K 设为 6。 |
| `-a` | 关 | 常规表达式使用与和反相，避免显式 XOR 和 MUX。 |
| `-m` | 开 | 默认附带 LUT 模块定义。指定一次省略定义。 |
| `-n` | 关 | 生成通用输出端口名和额外的连续赋值。 |
| `-h` | — | 打印用法。 |

## 易错点

- `-K` 不会自动完成技术映射。若某个节点输入过多，写出会失败。先完成对应宽度的映射。
- 省略模块定义后需由下游提供相同接口的模块。普通读取器的语法范围有限，第二例只检查了写出内容和内存统计。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L171) · `io.c`
- [参数优先级和输出路径](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3925-L4001) · `io.c`
- [普通写出](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L60-L101) · `ioWriteVerilog.c`
- [LUT 模块定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L799-L813) · `ioWriteVerilog.c`
- [真值表和引脚顺序](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L837-L919) · `ioWriteVerilog.c`
- [节点输入数检查与模块开关](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteVerilog.c#L985-L1025) · `ioWriteVerilog.c`
