# `testcex`

[English](../../en/commands/testcex.md)

在目标图上回放当前反例，检查它实际触发的输出。默认检查 GIA，`-a` 切换到普通 AIG。

![重放保存的输入 → 还原状态轨迹 → 检查报告的失败点 · 在 bug.blif 上，重放到第 2 帧时 bad = 1。这能核验该反例，不能排除更短的反例。](../figures/testcex.svg)

## 何时用

本例先用有界模型检查寻找反例。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 3
testcex -a
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
Main AIG: The cex is correct.
```

## 工作原理

示例中 `bmc` 报告第 2 帧输出 0 被触发。`The cex is correct` 确认同一条输入序列可以重现该事件，其他轨迹仍可能更短。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
testcex [-O num] [-ah]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 主输出列表中真实主输出的数量 | 0 |
| `-a` | 切换检查普通工作区的 AIG 或 GIA 工作区的图 | &-AIG |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L97) · [`Abc_CommandTestCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L742)

处理函数中出现的符号 · [`Abc_NtkVerifyCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L793) · [`Gia_ManFindFailedPoCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L814)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [术语表](../glossary.md)
