# `%read`

[English](../../en/commands/word-read.md)

把支持的 Verilog、SMT 或 NDR 设计载入字级工作区，保留运算符和位宽供分析。

![Verilog、SMT 或 NDR → 保留运算与位宽 → 字级工作区](../figures/word-read.svg)

## 何时用

想保留加法、乘法等整字运算，准备继续做字级分析时使用。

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

读取器依据输入类型构造字级对象。示例先用 `%ps` 确认两入一出的接口。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%read [-opivh] <file_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-o` | 切换旧版 SMT-LIB 解析器 | 否 |
| `-p` | 切换 SMT-LIB 语法树输出 | 否 |
| `-i` | 切换是否仅读取接口 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L81) · [`Abc_CommandReadWlc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L152)

处理函数中出现的符号 · [`Wlc_TransferPioNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L154) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L195) · [`Extra_FileNameExtension`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L203) · [`Wlc_ReadVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L205) · [`Wlc_ReadSmt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L210)

[`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
