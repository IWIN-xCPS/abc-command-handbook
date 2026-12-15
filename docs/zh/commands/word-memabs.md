# `%memabs`

[English](../../en/commands/word-memabs.md)

在内存抽象和反例检查间迭代，减少验证时必须显式表示的存储状态。

![存储状态 → 抽象存储器 → 核查反例](../figures/word-memabs.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read memory.v
%memabs -I 10
```

## 工作原理

检查候选轨迹中同址读写能否同时成立，用不可实现的访问关系约束下一轮搜索。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%memabs [-I num] [-dwvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 反例引导抽象细化（CEGAR）的最大迭代次数 | 1000 |
| `-d` | 切换是否把抽象结果导出为 AIG | 否 |
| `-w` | 切换 PDR 详细输出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L89) · [`Abc_CommandMemAbs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1049)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1051) · [`Wlc_NtkMemAbstract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1089)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
