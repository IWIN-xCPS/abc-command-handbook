# `send_status`

[English](../../en/commands/send_status.md)

在桥接会话中把当前求解状态及可用反例交给宿主。

![求解结果与可用轨迹 → 桥接会话通道 → 宿主进程收到状态](../figures/send_status.svg)

## 何时用

普通终端查看结果可用 `print_status`。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
send_status
```

## 工作原理

当前状态为 SAT 时，桥接接口还要求会话里存有具体反例。若反例已清空，命令会报错并停止发送。

验证状态关联特定设计、输出和求解轮次。状态记录可供脚本在求解后决定下一步。

## 参数

```text
send_status
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

换设计或重新求解时要防止读到上一轮结果。未决、证明成立和发现反例应分别处理。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L77) · [`Abc_CommandSendStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L200)

处理函数中出现的符号 · [`Gia_ManToBridgeResult`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L202)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [术语表](../glossary.md)
