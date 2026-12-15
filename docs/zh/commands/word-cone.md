# `%cone`

[English](../../en/commands/word-cone.md)

从指定输出向后收集依赖节点，生成较小的字级网络。输出序号从 0 开始。

![输出 k（从 0 起） → 回溯依赖 → 字级逻辑锥](../figures/word-cone.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

```abc
%read examples/flows/and.v
%cone -O 0
%ps
```

输出示例

```text
Extracting output 0 as a combinational word-level network.
gate2_o0_comb        : PI =    2  PO =    1  FF =    0  Obj =      0  Mem = 0.003 MB
```

## 工作原理

示例从编号 0 的输出抽取组合锥。只保留追溯该输出时需要访问的依赖。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%cone [-OR num] [-isvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 首个提取的字级输出编号，从 0 开始 | -1 |
| `-R num` | 要提取的字级输出总数 | 1 |
| `-i` | 切换是否将全部主输入纳入支持集 | 否 |
| `-s` | 切换时序逻辑锥提取 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L85) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L538)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L540) · [`Wlc_NtkCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L590) · [`Wlc_NtkNewName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L596) · [`Wlc_NtkMarkCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L597) · [`Wlc_NtkDupDfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L598)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
