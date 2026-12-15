# `@read`

[English](../../en/commands/sn-read.md)

将二进制 SN 设计装入层次工作区。

![二进制 SN 文件 → 装载模块定义 → SN 层次设计](../figures/sn-read.svg)

## 何时用

读取后检查模块和顶层，再进行局部映射。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@check
```

## 工作原理

未指定 `-M` 时选文件中最后一个模块为顶层。若文件包含多个可能的入口，可在读入时用 `-M top` 明确选择，再核对 `Top module`。需要打印顶层名时用 `@read -v design.sn`。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@read [-Mvh] <file.sn>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 选择顶层模块 | last module |
| `-v` | 打印详细输出 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1121) · [`Sn_CommandRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1153)

处理函数中出现的符号 · [`Sn_ManReadBinary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1183) · [`Sn_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1186)

[`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
