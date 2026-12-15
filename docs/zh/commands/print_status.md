# `print_status`

[English](../../en/commands/print_status.md)

查看最近一次验证的结果，以及是否找到了反例。

![存在反例 → 跟踪两拍内的 qr → 第 2 帧触发输出 0 · bug.blif 中 en 连续两拍为 1 后，两个寄存器都为 1。第 0 帧是初态，Po 表示触发错误的输出编号。](../figures/print_status.svg)

## 何时用

跑完 `sat`、`bmc` 或 `pdr`，想知道有没有找到反例时就用它。

## 快速上手

```abc
read examples/flows/bug.blif
strash
bmc -F 4
print_status
```

输出示例

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
Status = 0  Frames = 2   CEX: Po =   0  Frame =   2  FF = 2  PI = 1  Bit =       5  1s =       2 (66.67 %)
```

## 工作原理

示例中 `Output 0` 在 `frame 2` 触发。初态算作第 0 帧，因此已经过两次状态更新。

验证状态关联特定设计、输出和求解轮次。状态记录可供脚本在求解后决定下一步。

## 参数

```text
print_status [-L file] [-osh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L file` | 日志文件名 | no logging |
| `-o` | 切换打印输出状态 | 否 |
| `-s` | 切换使用精简输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

换设计或重新求解时要防止读到上一轮结果。未决、证明成立和发现反例应分别处理。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L120) · [`Abc_CommandPrintStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1720)

处理函数中出现的符号 · [`Abc_NtkDumpOneCexSpecial`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1722) · [`Abc_NtkPrintPoEquivs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1723) · [`Abc_CexPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1771) · [`Abc_ObjName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1815) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1815)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
