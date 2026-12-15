# `@opt_mux4`

[English](../../en/commands/sn-opt_mux4.md)

针对四输入 LUT 平衡多路器树并压缩三元组合，适合在 LUT 映射前评估选择逻辑。

![多路器树 → 平衡并压缩三元组合 → 适配四输入 LUT](../figures/sn-opt_mux4.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@opt_mux4 -n
```

## 工作原理

`-L 0` 会按类型选取门槛，总线为 8 个选择器，标量为 32 个。日志中的 `estimated LUT4 saving` 是预测值，可用实际映射复核。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@opt_mux4 [-M module] [-L num] [-anvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 选择模块及其可达层次 | current top |
| `-L num` | 优先级链的最少多路器数（0 表示总线选 8，标量选 32） | 0 |
| `-a` | 切换仅优化面积且无深度保护的压缩 | 否 |
| `-n` | 切换预览模式，保持 SN 和 GIA 不变 | 否 |
| `-v` | 切换逐模块的重写计数 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1127) · [`Sn_CommandOptMux4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1446)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1470) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1471) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1474) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1477) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1486)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
