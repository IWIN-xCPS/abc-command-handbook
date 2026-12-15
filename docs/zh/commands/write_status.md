# `write_status`

[English](../../en/commands/write_status.md)

保存最近一次求解的状态日志。需要完整的网络和见证时还要分别导出相应文件。

![寻找满足赋值 → 求解器找到 11 → 记录 SAT 结果 · 下一次查询会替换结果，应在此之前保存。日志单独保存求解信息，与电路文件分开。](../figures/write_status.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md) → [`sat`](sat.md)

## 快速上手

```abc
read_truth 8
strash
sat
write_status state.log
```

生成文件 · `state.log`

输出示例

```text
SATISFIABLE    Time =     0.00 sec
```

## 工作原理

示例把 SAT 结果保存为 `state.log`。在下一轮求解覆盖状态前写出文件。

验证状态关联特定设计、输出和求解轮次。状态记录可供脚本在求解后决定下一步。

## 参数

```text
write_status [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

换设计或重新求解时要防止读到上一轮结果。未决、证明成立和发现反例应分别处理。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L177) · [`IoCommandWriteStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4348)

处理函数中出现的符号 · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4352)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`sat`](sat.md) · [术语表](../glossary.md)
