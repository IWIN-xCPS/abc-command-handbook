# `cexsave`

[English](../../en/commands/cexsave.md)

将当前时序反例复制到独立保存槽，供后续加载或合并。

![当前反例在第 2 帧触发 → 复制反例 → 替换保存槽中的轨迹 · 连续两拍的高电平 en 是反例的一部分。再次执行 cexsave 会覆盖唯一的保存副本。](../figures/cexsave.svg)

## 何时用

本例先用有界模型检查寻找反例。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 3
cexsave
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
```

## 工作原理

示例先通过 BMC 找到第 2 帧的违例。再次保存会释放旧副本，因此同一保存槽只能保留一条轨迹。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
cexsave [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L98) · [`Abc_CommandCexSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L845)

处理函数中出现的符号 · [`Abc_CexDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L865)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [术语表](../glossary.md)
