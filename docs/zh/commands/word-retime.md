# `%retime`

[English](../../en/commands/word-retime.md)

对 NDR 设计尝试移动寄存器边界。

![NDR 数据通路 → 尝试移动寄存器 → 可行时更新边界](../figures/word-retime.svg)

## 何时用

比较前后路径时明确是否计入输入输出延迟。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%retime design.ndr
```

## 工作原理

算法在字级边界上评估寄存器移动。比较时要保持运算位宽和延时模型一致。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%retime [-isdvh] [file.ndr]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 切换忽略输入输出路径的延迟 | 否 |
| `-s` | 切换在记录寄存器移动时略过简单节点 | 否 |
| `-d` | 切换是否以 Verilog 导出网络 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L94) · [`Abc_CommandRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1496)

处理函数中出现的符号 · [`Wln_NtkRetimeTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1498) · [`Wln_NtkFromNdr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1530) · [`Wln_NtkRetimeCreateDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1536) · [`Wln_NtkRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1537) · [`Wln_NtkFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1538)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
