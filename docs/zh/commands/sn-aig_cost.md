# `@aig_cost`

[English](../../en/commands/sn-aig_cost.md)

逐模块估算结构哈希后的与节点数和层数，给寄存器及存储位分配额外面积权重。原设计保持不变。

![模块逻辑 → 与节点哈希、状态加权 → 面积估计与层数](../figures/sn-aig_cost.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@aig_cost -a
```

## 工作原理

按默认权重，8 个触发器位计 8 × 8 = 64，128 个 SRAM 位也计 128 × 0.5 = 64。模块内部的层数只覆盖该模块，不能直接当作跨层次的最长延迟。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@aig_cost [-M module | -a] [-D flop_area] [-R sram_area] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M str` | 帮助记录 · 模块名或模块编号 mID | current top and its reachable masters |
| `-a` | 帮助记录 · 评估全部模块定义，展开后的总计仍以当前顶层为准 | — |
| `-D num` | 帮助记录 · 每个触发器位的面积，须为正 | 8 |
| `-R num` | 帮助记录 · 每个 SRAM 位的面积，须为正 | 0.5 |
| `-v` | 帮助记录 · 显示各模块定义的局部代价和实例数 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1123) · [`Sn_CommandAigCost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L294)

处理函数中出现的符号 · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L296) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L321) · [`Sn_CommandModuleId`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L322) · [`Sn_AigCostCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L325) · [`Sn_AigCostPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L327)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
