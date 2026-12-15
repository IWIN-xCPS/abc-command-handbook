# `%ps`

[English](../../en/commands/word-ps.md)

统计字级端口、寄存器和运算对象。位展开后再用 &ps 查看二输入与节点。

![用 %read 读取 and.v → 检查字级电路 → 读取端口和状态计数 · 输入 a 和 b 驱动输出 y。FF = 0 表示示例中没有触发器。](../figures/word-ps.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

```abc
%read examples/flows/and.v
%ps
```

输出示例

```text
gate2                : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## 工作原理

本例的 `PI = 2`、`PO = 1`、`FF = 0` 表示两入一出的组合设计。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%ps [-cbamdtovh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换逻辑锥输出 | 否 |
| `-b` | 切换是否打印乘法器 | 否 |
| `-a` | 切换是否打印加法器 | 否 |
| `-m` | 切换存储器信息输出 | 否 |
| `-d` | 切换分布统计输出 | 否 |
| `-t` | 切换左右两侧统计输出 | 否 |
| `-o` | 切换全部对象的打印 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L84) · [`Abc_CommandPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L449)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L451) · [`Wlc_NtkPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L500) · [`Wlc_NtkProfileCones`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L502) · [`Wlc_NtkPrintNodes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L504) · [`Wlc_NtkPrintMemory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L508)

[`%read`](word-read.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
