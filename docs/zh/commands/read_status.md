# `read_status`

[English](../../en/commands/read_status.md)

从验证日志恢复求解状态，配合 write_status 在会话间传递结果。

![write_status 日志 → 恢复验证数据 → 会话求解状态](../figures/read_status.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`strash`](strash.md) → [`sat`](sat.md) → [`write_status`](write_status.md)

## 快速上手

```abc
read_truth 8
strash
sat
write_status state.log
read_status state.log
print_status
```

生成文件 · `state.log`

输出示例

```text
SATISFIABLE    Time =     0.00 sec
Status = 0  Frames = -1   CEX: Po =  -1  Frame =  -1  FF = 0  PI = 0  Bit =       0  1s =       0 (  nan %)
```

## 工作原理

示例从日志取回 SAT 状态。检查其关联的目标和帧数，再决定是否需要重放见证。

验证状态关联特定设计、输出和求解轮次。状态记录可供脚本在求解后决定下一步。

## 参数

```text
read_status [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

换设计或重新求解时要防止读到上一轮结果。未决、证明成立和发现反例应分别处理。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L140) · [`IoCommandReadStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1717)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`sat`](sat.md) · [`write_status`](write_status.md) · [术语表](../glossary.md)
