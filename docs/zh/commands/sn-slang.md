# `@slang`

[English](../../en/commands/sn-slang.md)

调用外部 sn 前端读取 Verilog 或 SystemVerilog，并可指定顶层模块。

![Verilog 或 SV → 外部 sn 前端 → SN 层次设计](../figures/sn-slang.svg)

## 何时用

运行前确认前端可用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@slang -M top design.sv
```

## 工作原理

`-D WIDTH=8` 向前端传入宏定义，可重复 `-D` 还原工程的预处理条件。用 `-v` 查看实际调用命令，便于核对顶层和输入文件。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@slang [-M <module>] [-D <definition>] [-B <module>] [-F <file>] [-pvh] <file_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 选择顶层模块 | — |
| `-F file` | 添加另一个 Verilog 或 SystemVerilog 输入文件 | — |
| `-D def` | 定义一个宏，格式为 NAME 或 NAME=value，可重复指定 | — |
| `-B name` | 将已声明的模块作为不透明黑盒导入，可重复指定 | — |
| `-I path` | 源码 · 本版明确报告不支持 | — |
| `-p` | 保留常量状态及未使用状态，供按位置匹配的组合等价检查使用 | 否 |
| `-v` | 打印外部命令和前端用时 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1120) · [`Sn_CommandSlang`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1202)

处理函数中出现的符号 · [`Sn_ReadHdl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1273) · [`Sn_ManAlloc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1279) · [`Sn_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1280)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
