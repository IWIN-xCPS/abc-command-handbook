# `rec_start3`

[English](../../en/commands/rec_start3.md)

启动 AIG 子图记录。

![选择子图输入数上限 → 新建或重启 LMS 记录器 → 可用 rec_add3 追加子图](../figures/rec_start3.svg)

## 何时用

省略文件可新建记录，也可载入原有 AIGER 库后继续工作。

## 快速上手

```abc
rec_start3 -K 6
read examples/pilot.blif
strash
rec_add3
rec_stop3
```

输出示例

```text
File name is not given on the command line. Starting a new record.
```

## 工作原理

示例省略文件名时出现 `Starting a new record`，表示空记录器已启动。`-K 6` 限制所收集子图的输入数，整个设计可以有更多主输入。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_start3 [-K num] [-C num] [-fxvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K num` | 最大输入数量 | 6 |
| `-C num` | 每个节点使用的最大割数（0 < num < 2^12） | 32 |
| `-f` | 切换仅记录函数，省略对应的 AIG 子图 | 否 |
| `-x` | LMS 中将识别出的三与门异或结构计作一个门和一层 | 否 |
| `-v` | 切换额外的详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L112) · [`Abc_CommandRecStart3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1423)

处理函数中出现的符号 · [`Abc_NtkRecXorMode3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1425) · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1483) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1508) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1514) · [`Abc_NtkRecStart3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1521)

[`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
