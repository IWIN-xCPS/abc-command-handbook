# `@put`

[English](../../en/commands/sn-put.md)

将先前通过 `@blast` 提取的模块逻辑回填到 SN 设计。先确认保存的模块边界与当前结果仍兼容。

![优化后的 GIA → 匹配保存的边界 → 回填 SN 模块](../figures/sn-put.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md) → [`@blast`](sn-blast.md) → [`@status`](sn-status.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@blast -c
@status
@put
```

## 工作原理

默认根据 GIA 上的映射信息选择与图、LUT 或标准单元回填路径。`-n` 另取本次提取产生且已完成库映射的普通网络。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@put [-nvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 选用核验过的已映射主网络作为输入，跳过 & 工作区的 GIA | — |
| `-v` | 打印重建统计 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1139) · [`Sn_CommandPut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3056)

处理函数中出现的符号 · [`Abc_NtkFromCellMappedGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3058) · [`Abc_NtkWriteMiniMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3059) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3083) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3085) · [`Sn_ManPutNtkStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3087)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [`@status`](sn-status.md) · [术语表](../glossary.md)
