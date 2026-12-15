# `%show`

[English](../../en/commands/word-show.md)

用外部图形工具查看字级网络的结构，可在位展开前检查数据流。

![字级运算 → 绘制依赖关系 → 外部查看器](../figures/word-show.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read examples/flows/and.v
%show
```

## 工作原理

先抽取目标输出锥，再沿图追踪某个数据字依次经过哪些运算。

图形视图把网络对象与依赖关系投影成节点和边。适合从输出反向追踪小逻辑锥。

## 参数

```text
%show [-mh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | 切换显示存储子系统 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

检查本地渲染器和图形环境。先缩小范围，避免把整张大图交给布局器。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L97) · [`Abc_CommandShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1671)

处理函数中出现的符号 · [`Wlc_NtkShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1673) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1674) · [`Wlc_NtkCollectMemory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1699)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`%read`](word-read.md) · [术语表](../glossary.md)
