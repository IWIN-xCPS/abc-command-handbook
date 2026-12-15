# `%collapse`

[English](../../en/commands/word-collapse.md)

把已保存的层次设计折叠为 AIG。

![模块实例 → 展开层次 → 单个 AIG](../figures/word-collapse.svg)

## 何时用

用 -T 指定目标模块，保留展开前的层次统计以便核对。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%collapse -T top
&ps
```

## 工作原理

展开从指定顶层出发，沿实例连接组合子模块。相同模块的两个实例可能接收不同的输入。

模块定义可被多个实例共享。层次表示保留实例边界，展平后则用互连把内部节点接到上层。

## 参数

```text
%collapse [-T module] [-crvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T module` | 指定设计的顶层模块 | 无 |
| `-c` | 切换折叠后对差异电路输出取反 | 否 |
| `-r` | 切换字级输入输出的位序 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

检查顶层和未解析模块。展平后层次名可能变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L59) · [`Abc_CommandCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L212)

处理函数中出现的符号 · [`Rtl_LibCollapse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L214) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L216) · [`Gia_ManInvertPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L257)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
