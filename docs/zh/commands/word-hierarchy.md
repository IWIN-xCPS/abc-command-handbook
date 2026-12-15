# `%hierarchy`

[English](../../en/commands/word-hierarchy.md)

标记指定模块，供后续展开过程选择是否把这些实例视为黑盒。

![指定模块 → 标记实例 → 后续可视为黑盒](../figures/word-hierarchy.svg)

## 何时用

要展开顶层逻辑，同时保留某些子模块的边界时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%hierarchy multiplier
```

## 工作原理

标记保存在层次库中，实际边界取决于之后展开设计时采用的设置。

模块定义可被多个实例共享。层次表示保留实例边界，展平后则用互连把内部节点接到上层。

## 参数

```text
%hierarchy [-vh] <module_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

检查顶层和未解析模块。展平后层次名可能变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L58) · [`Abc_CommandHierarchy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L159)

处理函数中出现的符号 · [`Wln_LibMarkHierarchy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L161) · [`Wln_AbcGetRtl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wln/wlnCom.c#L162)

[`read`](read.md) · [`read_verilog`](read_verilog.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
