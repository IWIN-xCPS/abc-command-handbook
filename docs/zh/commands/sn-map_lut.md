# `@map_lut`

[English](../../en/commands/sn-map_lut.md)

保留模块层次，分别运行各分区的 LUT 映射脚本。串行模式会把最后处理的分区留在 GIA 工作区。

![层次分区 → 分别执行映射 → 各分区中的 LUT](../figures/sn-map_lut.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@map_lut
@ps
```

## 工作原理

默认每个分区先跑 `&resyn3`，再用 `&if -m -K 6` 映射。要单独调试其中一个分区，用 `-E part` 导出各分区的 AIG，命令会在综合前停止。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@map_lut [-M module] [-S "commands" | -F script] [-P num] [-E prefix] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 映射从该根节点可达的模块 | current top |
| `-S cmds` | 逐分区执行的 ABC 命令 | &resyn3; &if -m -K 6 |
| `-F file` | 从文件读取逐分区执行的 ABC 命令 | — |
| `-P num` | 使用 num 个进程，P > 1 要求支持 pthreads 且构建平台为非 Windows | 1 |
| `-E pref` | 将各分区 AIG 导出为 pref_&lt;id>_&lt;module>.aig，在综合前停止 | — |
| `-v` | 按模块打印映射统计 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1142) · [`Sn_CommandMapLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3450)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3515) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3517) · [`Sn_CommandRejectLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3524) · [`Sn_SourceCommand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3528) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3536)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
