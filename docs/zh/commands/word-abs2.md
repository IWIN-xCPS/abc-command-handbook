# `%abs2`

[English](../../en/commands/word-abs2.md)

使用第二套字级抽象流程。与 %abs 比较时固定运算位宽门槛，再比较细化轮数和结论。

![固定位宽门槛 → 第二套引擎细化 → 与 %abs 比较](../figures/word-abs2.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read model.v
%abs2 -M 16
```

## 工作原理

此入口调用 `Wlc_NtkAbsCore2`。比较抽象策略时记录每轮恢复的逻辑量和最后的验证状态。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%abs2 [-AMXFI num] [-xvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 纳入抽象的加减法器最小位宽 | 1000000000 |
| `-M num` | 纳入抽象的乘法器最小位宽 | 1000000000 |
| `-X num` | 纳入抽象的多路选择器最小位宽 | 1000000000 |
| `-F num` | 纳入抽象的寄存器最小位宽 | 1000000000 |
| `-I num` | 反例引导抽象细化（CEGAR）的最大迭代次数 | 1000 |
| `-x` | 切换字级差异电路输出的异或处理 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换 PDR 详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L88) · [`Abc_CommandAbs2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L935)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L937) · [`Wlc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L940) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1018) · [`Wlc_NtkAbsCore2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1021)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
