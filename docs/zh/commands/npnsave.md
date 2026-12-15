# `npnsave`

[English](../../en/commands/npnsave.md)

将当前六输入函数库写入文件，以便后续会话通过 `npnload` 读取。

![六输入函数 → 保存当前 NPN 库 → 供 npnload 读取的文件](../figures/npnsave.svg)

## 何时用

结束会话前保存函数库，下一次可以直接载入。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
npnsave functions.npn
```

## 工作原理

入口把文件名直接交给 `Npn_ManSave`。若要保存的是当前电路及其端口，应另行导出网表。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
npnsave <filename>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L148) · [`Abc_CommandNpnSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3449)

处理函数中出现的符号 · [`Npn_ManSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3451)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
