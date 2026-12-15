# `rec_merge3`

[English](../../en/commands/rec_merge3.md)

把另一个 AIGER 库并入当前 LMS 记录，合并后可先检查统计再决定是否导出。

![另一份 AIGER 库 → 核对输入数 → 并入当前 LMS 库](../figures/rec_merge3.svg)

## 何时用

示例准备步骤 · [`rec_start3`](rec_start3.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
rec_start3 base.aig
rec_merge3 extra.aig
rec_ps3
```

## 工作原理

导入库的输入数必须与当前库一致。若用六输入库起步，应选择另一个六输入库，并在合并后检查 `rec_ps3` 的函数类和子图数。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_merge3 [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L123) · [`Abc_CommandRecMerge3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2066)

处理函数中出现的符号 · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2087) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2110) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2116) · [`Abc_NtkRecLibMerge3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2123)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
