# `%short_names`

[English](../../en/commands/word-short_names.md)

给字级对象生成短名以简化导出文本。需要跟踪原始信号名时先保留原设计。

![原始信号名 → 分配短标识 → 导出时使用短名](../figures/word-short_names.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

```abc
%read examples/flows/and.v
%short_names
%ps
```

输出示例

```text
gate2                : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## 工作原理

短名用于简化标识符。改名前后可比较端口数并保存名称对照，方便追溯波形。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%short_names [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L96) · [`Abc_CommandShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1627)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1629) · [`Abc_CommandProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1647) · [`Wlc_NtkShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1650)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
