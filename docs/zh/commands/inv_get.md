# `inv_get`

[English](../../en/commands/inv_get.md)

把 PDR 产生的不变式转换成普通工作区的网络。

![PDR 不变式 → 子句转为逻辑 → 普通网络](../figures/inv_get.svg)

## 何时用

未决状态下提取的子句需要另行验证。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
inv_get
```

## 工作原理

将不变式视为状态位上的布尔函数后，就能用普通逻辑网络命令观察其结构。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
inv_get [-fvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 切换从 GIA 工作区读取触发器名 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L103) · [`Abc_CommandInvGet`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1891)

处理函数中出现的符号 · [`Wlc_NtkGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1893) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1895) · [`Wlc_AbcGetInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1915)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
