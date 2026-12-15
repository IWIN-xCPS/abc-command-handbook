# `read_aiger`

[English](../../en/commands/read_aiger.md)

从二进制 AIGER 文件恢复与反相器图、输入输出和寄存器，放入普通工作区。

![AIGER 文件头 → 读出五个数字 → 检查变量编号 · named.aig 有 10 个输入、0 个锁存器、20 个与节点。3 个输出引用已有信号，不占新编号，因此 M 为 30。](../figures/read_aiger.svg)

## 何时用

已有 `.aig` 文件时，用它直接载入 AIG，接着做逻辑优化或时序验证。标准 `abc.rc` 简写为 `ra`。

## 快速上手

```abc
read examples/pilot.blif
strash
write_aiger -s named.aig
read_aiger named.aig
print_stats
cec examples/pilot.blif
```

先用 [`write_aiger`](write_aiger.md) 生成带名称的文件，再读回。结果为 10 个输入、3 个输出、20 个与节点、7 层。[`cec`](cec.md) 在结构哈希后判定等价。

```abc
read examples/flows/safe.blif
strash
write_aiger -s state.aig
read_aiger state.aig
print_stats
pdr
```

时序示例读回后 `lat = 2`、`and = 3`，可以直接运行 [`pdr`](pdr.md)。`Property proved.` 表示从给定初态出发不会触发 `bad`。

## 工作原理

### 怎样读文件头

普通二进制 AIGER 的首行是 `aig M I L O A`。`I,L,O,A` 分别是输入、锁存器、输出和与节点数量。此读取器要求最大变量号 `M = I + L + A`。第一例的文件头为 `aig 30 10 0 3 20`，输出只引用已有信号，无需多算三个变量。

每条边用文字表示。变量 i 的正文字是 `2i`，反文字是 `2i+1`。读取器解码与门的输入差值，重建与节点，再连接寄存器和输出。例如文字 4 和 5 表示同一变量的正、反两种极性。

## 参数

`read_aiger [-ch] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | 二进制 AIGER 文件路径。 |
| `-c` | 开 | 读入后检查网络。指定一次关闭检查。 |
| `-h` | — | 打印用法。 |

## 易错点

- 文件头检查接受 `aig` 和 ABC 紧凑格式 `aig2`。ASCII 版本 `aag` 即使改名为 `.aig` 也会失败。
- 此版本拒绝带 justice 或 fairness 活性条件的文件。约束输出会有专门提示，应将它们与坏输出区分。
- 无符号表时会生成短名称。需要按名称核对时，导出端应保留符号。读取成功会替换当前网络、清空验证状态。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L123) · `io.c`
- [入口和状态更新](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L352-L394) · `io.c`
- [文件头检查和性质计数](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadAiger.c#L345-L421) · `ioReadAiger.c`
- [图解码与初值](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadAiger.c#L441-L556) · `ioReadAiger.c`
- [符号和缺省命名](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadAiger.c#L567-L646) · `ioReadAiger.c`

- [The AIGER And-Inverter Graph (AIG) Format](https://fmv.jku.at/papers/Biere-FMV-TR-07-1.pdf) 解释基本文件头、文字编号和二进制差值编码。
