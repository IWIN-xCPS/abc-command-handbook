# `read_verilog`

[English](../../en/commands/read_verilog.md)

读取 ABC 支持的结构化 Verilog 子集，将选定的顶层电路载入普通工作区。

![and.v → 解析 assign y = a & b → 一个与门驱动 y · 顶层模块 gate2 有两个输入和一个输出。用 cec 将其与 and.blif 比较。](../figures/read_verilog.svg)

## 何时用

已有简单的门级网表、连续赋值表达式，或想检查 [`write_verilog`](write_verilog.md) 的常规输出时使用。标准简写为 `rv`。

## 快速上手

```abc
read_verilog examples/flows/and.v
print_stats
cec examples/flows/and.blif
```

`and.v` 的 `assign y = a & b` 对应一个二输入与门。日志中 `gate2`、`i/o = 2/1`、`nd = 1` 与此相符。[`cec`](cec.md) 确认它与 BLIF 实现等价。

```abc
read examples/pilot.blif
strash
write_verilog net.v
read_verilog net.v
strash
print_stats
cec examples/pilot.blif
```

读回 `net.v` 后用 [`strash`](strash.md) 将表达式展开为 AIG。此例得到 20 个与节点、7 层，功能与原文件一致。

## 工作原理

### 从模块到网络

`Ver_ParseFile` 解析模块定义，识别端口、连线、门实例和支持的表达式。比如第一例用 `a,b` 驱动函数 `a ∧ b`，又将其输出连到 `y`。输入 `01` 时得到 0，`11` 时得到 1。

`Io_ReadVerilog` 查找未被其他模块实例化的根模块。若有多个，会打印候选并选第一个。常规 `Io_Read` 随后按需展平逻辑层次并转为逻辑网络。成功后，旧网络被替换，验证状态清空。

## 参数

`read_verilog [-mcbh] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | Verilog 网表文件。 |
| `-m` | 关 | 启用映射网表模式，预先加载匹配的单元库。 |
| `-c` | 开 | 控制读入时的网络检查。 |
| `-b` | 关 | 使用屏障缓冲器表示层次边界。 |
| `-h` | — | 打印用法。 |

## 易错点

- 该解析器仅支持有限语法。复杂行为级 RTL、生成语句或 SystemVerilog 应先由相应前端展开为可读网表。
- 命令没有选择顶层的参数。将测试平台与目标模块分开，确认日志中的模块名、端口数和寄存器数。
- 同一网络混用映射单元与逻辑赋值可能报错。先核对库、实例名和引脚，再考虑转换网表。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L139) · `io.c`
- [命令选项与网络替换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1652-L1704) · `io.c`
- [顶层选择](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadVerilog.c#L48-L86) · `ioReadVerilog.c`
- [映射与逻辑混用检查](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/ver/verCore.c#L358-L396) · `verCore.c`
- [模块内部语法分派](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/ver/verCore.c#L478-L543) · `verCore.c`
- [层次与逻辑转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L241-L306) · `ioUtil.c`
