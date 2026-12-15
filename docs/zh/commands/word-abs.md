# `%abs`

[English](../../en/commands/word-abs.md)

按位宽门槛抽象字级算术和状态对象。先从宽乘法器入手，检查简化模型是否仍会暴露目标错误。

![宽位运算 → 按位宽抽象 → 核查反例是否真实](../figures/word-abs.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read model.v
%abs -M 16
```

## 工作原理

以自由输入替代宽运算的结果可缩小位级问题，但也允许出现原运算无法产生的值。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%abs [-AMXFIL num] [-dxvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 纳入抽象的加减法器最小位宽 | 1000000000 |
| `-M num` | 纳入抽象的乘法器最小位宽 | 1000000000 |
| `-X num` | 纳入抽象的多路选择器最小位宽 | 1000000000 |
| `-F num` | 纳入抽象的寄存器最小位宽 | 1000000000 |
| `-I num` | 反例引导抽象细化（CEGAR）的最大迭代次数 | 1000 |
| `-L num` | 每类信号的数量上限 | 1000000000 |
| `-d` | 切换抽象模型构造方法 | 否 |
| `-x` | 切换字级差异电路输出的异或处理 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换 PDR 详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L86) · [`Abc_CommandAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L805)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L807) · [`Wlc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L810) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L902) · [`Wlc_NtkAbsCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L905)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
