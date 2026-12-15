# `@partition`

[English](../../en/commands/sn-partition.md)

将模块内工作量拆为无环分块，并复查实际面积上限。不可再分的超限模块会保留并报告。

![模块内部逻辑 → 划分无环块 → 复核面积上限](../figures/sn-partition.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@partition -A 10000
```

## 工作原理

强连通分量中的节点沿依赖关系可互相到达，强行切开会让分块之间形成环。用 `-p -v` 查看这类不可拆组是否已经超过 `-A`。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@partition [-M module | -a] [-A area] [-B percent] [-P passes] [-S seed] [-J splits] [-C levels] [-D flop_area] [-R sram_area] [-pvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M str` | 帮助记录 · 模块名或模块编号 mID | current top and its reachable masters |
| `-a` | 帮助记录 · 检查全部模块定义 | — |
| `-A num` | 帮助记录 · 局部面积上限，须为正 | 100000 |
| `-D num` | 帮助记录 · 每个触发器位的面积，须为正 | 8 |
| `-R num` | 帮助记录 · 每个 SRAM 位的面积，须为正 | 0.5 |
| `-B num` | 帮助记录 · 相对平衡容差，以百分比计 | 10 |
| `-P num` | 帮助记录 · 每次二分的 FM 优化轮数（0 至 1000） | 4 |
| `-S num` | 帮助记录 · 确定性种子（0 使用固定的就绪顺序） | 1 |
| `-C num` | 帮助记录 · 可选的粗化层数（0 至 16） | 0 |
| `-J num` | 帮助记录 · 最多接受的二分次数（0 至 1000000） | 1024 |
| `-p` | 帮助记录 · 预览代价和不可再分的组，保持设计不变 | — |
| `-v` | 帮助记录 · 打印拆分细节，预览时打印每个模块定义 | — |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1124) · [`Sn_CommandPartition`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L349)

处理函数中出现的符号 · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L351) · [`Prt_RunOptionsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L363) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L401) · [`Sn_CommandModuleId`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L402) · [`Prt_SnPartition`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L412)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
