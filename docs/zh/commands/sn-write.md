# `@write`

[English](../../en/commands/sn-write.md)

按后缀写出 SN 二进制文件或 Verilog 系列网表。写 Verilog 时可尽量保留唯一信号名和实例名。

![SN 层次设计 → 按后缀选择格式 → 二进制 SN 或 Verilog](../figures/sn-write.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@write -n result.v
```

## 工作原理

希望以后用 `@read` 接着处理时选 `.sn`。导出 `.v` 或 `.sv` 时，即使指定 `-n`，名称冲突仍可能引起转义或重命名。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@write [-nh] <file.sn|file.v|file.sv>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 在 Verilog 中保留唯一的信号名和实例名，冲突时转义或安全改名 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1143) · [`Sn_CommandWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3607)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3621) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3623) · [`Sn_FileHasSuffix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3625)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
