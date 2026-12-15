# `send_aig`

[English](../../en/commands/send_aig.md)

在桥接模式中将当前图发送给宿主进程。普通交互会话没有这一通道。

![默认选取 GIA → 桥接会话通道 → 宿主进程收到电路图](../figures/send_aig.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
send_aig
```

## 工作原理

默认读取 `&` 工作区。指定一次 `-a` 会切换到普通工作区，这条路径要求网络已做结构哈希。

验证状态关联特定设计、输出和求解轮次。状态记录可供脚本在求解后决定下一步。

## 参数

```text
send_aig -a
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换是否发送 & 工作区中的 AIG | 是 |
| `-h` | 显示命令用法 | — |
| `-b` | **仅帮助列出**。切换是否发送标为 abstraction 的网表 | 否 |

## 易错点

换设计或重新求解时要防止读到上一轮结果。未决、证明成立和发现反例应分别处理。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L76) · [`Abc_CommandSendAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L121)

处理函数中出现的符号 · [`Gia_ManToBridgeAbsNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L156) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L172) · [`Gia_ManFromAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L173) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L174)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
