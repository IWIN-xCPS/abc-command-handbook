# `@opt_mux`

[English](../../en/commands/sn-opt_mux.md)

在寄存器输入的多路器锥中找出重复的数据选项并共享，减少重复的选择逻辑。

![寄存器前的多路器 → 共享重复的数据项 → 精简选择逻辑](../figures/sn-opt_mux.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@opt_mux -v
```

## 工作原理

若两个互斥分支都向寄存器写入同一个值，可合并选择条件后只保留一份数据分支。有优先级的条件还要保留较早分支的覆盖关系。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@opt_mux [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印变换统计 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1136) · [`Sn_CommandOptMux`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2007)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2023) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2025) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2031) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2041) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2051)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
