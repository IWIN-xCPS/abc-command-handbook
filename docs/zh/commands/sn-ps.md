# `@ps`

[English](../../en/commands/sn-ps.md)

按模块查看 SN 设计规模。`-d` 展开统计对象类型与位宽，`-a` 可查看物理单元分布和 Liberty 面积。

![SN 模块 → 选择统计层级 → -d 位宽或 -a 面积](../figures/sn-ps.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@ps -d
```

## 工作原理

先用 `-M top -v` 看从顶层可达的实例，再用 `-M top -d` 统计展开后的对象。重复引用同一模块会影响展开数量，即使定义只有一份。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@ps [-M module] [-advh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 选择一个模块及其层次 | print all module definitions |
| `-a` | 打印物理单元数、直方图和 Liberty 面积（无需 SCL） | — |
| `-d` | 打印展开层次的对象类型和位宽分布 | — |
| `-v` | 打印以所选模块为根的层次 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1144) · [`Sn_CommandPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3672)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3712) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3714) · [`Sn_DesignHasType`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3725) · [`Sn_FormatMemory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3728) · [`Sn_ModulePrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3743)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
