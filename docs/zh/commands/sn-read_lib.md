# `@read_lib`

[English](../../en/commands/sn-read_lib.md)

装入并核验 SN 映射目标，保留解析顺序中的单元编号。二进制目标还需要大小和哈希均匹配的原始文本。

![目标库 → 核验来源与单元编号 → SN 映射目标](../figures/sn-read_lib.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@read_lib cells.lib
```

## 工作原理

同时加载多个库时，时间和负载单位必须一致。若名义工艺条件不同，仍可按功能和面积匹配，但本版会关闭 SCL 时序分析与尺寸调整。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@read_lib [-m] <file.lib|file.snlib> [file.lib|file.snlib ...]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | 启用已核验物理引脚对应关系的双输出映射单元 | — |
| `-h` | 显示用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1140) · [`Sn_CommandReadLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2643)

处理函数中出现的符号 · [`Abc_SclProduceGenlibStrSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2645) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2664) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2666) · [`Abc_SclReadLiberty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2793) · [`Abc_SclLibFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2803)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
