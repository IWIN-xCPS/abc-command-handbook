# `write_aiger_cex`

[English](../../en/commands/write_aiger_cex.md)

将当前保存的反例写为 AIGER 见证，供其他验证工具重放。

![已存反例 → 编码见证轨迹 → AIGER 见证文件](../figures/write_aiger_cex.svg)

## 何时用

本例先用有界模型检查寻找反例。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 4
write_aiger_cex bad.cex
```

生成文件 · `bad.cex`

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.02 sec
```

## 工作原理

示例把第 2 帧触发的轨迹保存为 `bad.cex`。重放方还需要与位序一致的原设计。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
write_aiger_cex [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L152) · [`IoCommandWriteAigerCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2395)

处理函数中出现的符号 · [`Io_WriteAigerCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2419)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [术语表](../glossary.md)
