# `dropsat`

[English](../../en/commands/dropsat.md)

根据逐输出反例数组把已找到反例的输出置零并清理逻辑，让后续求解集中于剩余目标。

![各输出的反例 → 将已被反驳的目标置零 → 清理剩余逻辑](../figures/dropsat.svg)

## 何时用

示例准备步骤 · [`bmc3`](bmc3.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
bmc3 -az -F 5
dropsat
```

## 工作原理

该命令需要每个输出都有对应数组位置。反例数组的长度若与当前输出数不同，程序会拒绝处理。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
dropsat [-sh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换是否跳过时序扫描 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L119) · [`Abc_CommandDropSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L824)

处理函数中出现的符号 · [`Abc_NtkDropSatOutputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L826) · [`Abc_NtkDarLatchSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L869)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`bmc3`](bmc3.md) · [术语表](../glossary.md)
