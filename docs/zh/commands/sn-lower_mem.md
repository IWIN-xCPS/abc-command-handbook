# `@lower_mem`

[English](../../en/commands/sn-lower_mem.md)

将选定的小型数组展开为寄存器和读多路器。越界读取返回零，越界写入被忽略。

![小型数组 → 分离存储和读取 → 寄存器与读多路器](../figures/sn-lower_mem.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@lower_mem -S 64
```

## 工作原理

`-S 64` 按单个数组的位宽乘深度筛选，8 位 × 8 项符合，8 位 × 16 项超限。配合 `-I` 时还必须匹配指定路径。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@lower_mem [-M module] [-I path]... [-S max_bits] [-acnh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M <str>` | 选择模块及其层次 | current top |
| `-S <num>` | 各数组位宽乘深度的上限，与路径选择取交集 | — |
| `-I <str>` | 相对选定根节点的存储器路径或实例子树 | — |
| `-a` | 显式选择全部原生存储器 | — |
| `-c` | 切换支持同一时钟下写入范围互不相交的常量写端 | 否 |
| `-n` | 预览展开结果和不支持的存储器 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1130) · [`Sn_CommandLowerMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1618)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1650) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1651) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1680) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1705) · [`Sn_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1706)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
