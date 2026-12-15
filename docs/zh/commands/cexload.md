# `cexload`

[English](../../en/commands/cexload.md)

从内部保存槽复制反例到当前会话，便于再次分析此前找到的轨迹。

![保存的反例在第 2 帧触发 → 复制到当前槽位 → 用 testcex 重放 · 载入后保存槽仍保留副本。重放前需确认寄存器和输入次序兼容。](../figures/cexload.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md) → [`cexsave`](cexsave.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 3
cexsave
cexload
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
```

## 工作原理

加载会复制已存轨迹，保存槽仍可再次读取。换到不同接口的网络后，应重新核对反例的输入位序。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
cexload [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L99) · [`Abc_CommandCexLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L886)

处理函数中出现的符号 · [`Abc_CexDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L906)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [`cexsave`](cexsave.md) · [术语表](../glossary.md)
