# `bms_stop`

[English](../../en/commands/bms_stop.md)

停止最优网络记录器。若要保留条目，在停止时给出输出文件名。

![正在运行的记录器 → 指定路径才保存条目 → 释放记录器](../figures/bms_stop.svg)

## 何时用

示例准备步骤 · [`bms_start`](bms_start.md)

## 快速上手

```abc
bms_start
bms_stop
```

## 工作原理

入口先检查记录器是否正在运行。若直接停止一个空会话，收到的是未启动提示，无法据此判断已有记录文件内容。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
bms_stop [-h] [file]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L66) · [`Abc_CommandBmsStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L356)

处理函数中出现的符号 · [`Abc_ExactIsRunning`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L358) · [`Abc_ExactStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L359)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [`bms_start`](bms_start.md) · [术语表](../glossary.md)
