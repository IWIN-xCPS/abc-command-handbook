# `@map_ff`

[English](../../en/commands/sn-map_ff.md)

为原生触发器和锁存器选择语义匹配的库单元。`-i` 仅调查，`-d` 会丢弃显式初值，可能改变功能。

![触发器和锁存器 → 逐位匹配语义 → 绑定库单元](../figures/sn-map_ff.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md) → [`@read_lib`](sn-read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@read_lib cells.lib
@map_ff -i
```

## 工作原理

`-i` 的 `eligible cells` 统计库里可供选择的单元。实际绑定还要逐位核对控制及初态，不能由候选数量推断所有寄存器都能映射。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@map_ff [-d | -i]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 丢弃显式寄存器初值，仅供物理评估 | — |
| `-i` | 调查所选时序单元，保持设计不变 | — |
| `-h` | 显示用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1134) · [`Sn_CommandMapFf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1821)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1834) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1835) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1890) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1897) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1900)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [`@read_lib`](sn-read_lib.md) · [术语表](../glossary.md)
