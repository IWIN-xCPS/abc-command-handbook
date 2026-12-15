# `%graft`

[English](../../en/commands/word-graft.md)

在层次设计中替换模块实例，适合对比接口相同的两种实现。

![模块实例 → 匹配替换端口 → 新实现](../figures/word-graft.svg)

## 何时用

先核实位宽及端口顺序。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%graft old_module new_module
```

## 工作原理

替换时由实例边界决定哪些信号需要重接。方向、位宽和参数化后的接口都要对齐。

模块定义可被多个实例共享。层次表示保留实例边界，展平后则用互连把内部节点接到上层。

## 参数

```text
%graft [-ivh] <module1_name> <module2_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 切换反向模块替换 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

检查顶层和未解析模块。展平后层次名可能变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L57) · [`Abc_CommandGraft`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L102)

处理函数中出现的符号 · [`Wln_LibGraftOne`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L104) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L105)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
