# `%memabs2`

[English](../../en/commands/word-memabs2.md)

建立存储器的抽象表示并更新字级网络，适合在位展开前观察建模规模。

![显式存储器 → 建立抽象模型 → 更新字级网络](../figures/word-memabs2.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read memory.v
%memabs2
%ps
```

## 工作原理

处理函数把抽象结果设为当前字级网络。先保存原始设计，方便对照端口及状态规模。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%memabs2 [-F num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 时间帧数 | 0 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L90) · [`Abc_CommandMemAbs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1113)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1115) · [`Wlc_NtkAbstractMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1147) · [`Wlc_AbcUpdateNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1148)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
