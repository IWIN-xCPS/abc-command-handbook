# `npnload`

[English](../../en/commands/npnload.md)

从已有文件加载六输入函数库，供后续按输入置换和极性归类时复用。

![已保存的 NPN 库 → 读入六输入函数 → 可复用的 NPN 类](../figures/npnload.svg)

## 何时用

已有按输入排列和极性整理好的函数库，想在新会话中继续使用时运行。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
npnload functions.npn
```

## 工作原理

六输入函数有 64 个输入组合。NPN 等价允许输入取反、输入置换和输出取反，用这些变换可复用同类函数。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
npnload <filename>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L147) · [`Abc_CommandNpnLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3409)

处理函数中出现的符号 · [`Npn_ManLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3411)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
