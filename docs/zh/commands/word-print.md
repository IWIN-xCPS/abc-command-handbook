# `%print`

[English](../../en/commands/word-print.md)

检查已载入层次库的模块及实例统计。

![已加载的层次设计 → 按模块分组 → 实例数](../figures/word-print.svg)

## 何时用

扁平的字级网络可另用 %ps 查看。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%print
```

## 工作原理

定义数与实例数是两个量，同一模块在顶层被引用三次仍只需要一份定义。

模块定义可被多个实例共享。层次表示保留实例边界，展平后则用互连把内部节点接到上层。

## 参数

```text
%print [-pdvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-p` | 切换层次结构输出 | 否 |
| `-d` | 切换设计内容输出 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

检查顶层和未解析模块。展平后层次名可能变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L61) · [`Abc_CommandPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L282)

处理函数中出现的符号 · [`Rtl_LibPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L284) · [`Rtl_LibPrintHieStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L285) · [`Rtl_LibPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L286) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L287)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
