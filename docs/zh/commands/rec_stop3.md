# `rec_stop3`

[English](../../en/commands/rec_stop3.md)

结束当前记录会话并释放子图存储。要保留结果，先执行 `rec_dump3`。

![先用 rec_dump3 导出 → 停止记录器 → 释放子图存储](../figures/rec_stop3.svg)

## 何时用

示例准备步骤 · [`rec_start3`](rec_start3.md)

## 快速上手

```abc
rec_start3 -K 6
rec_stop3
```

输出示例

```text
File name is not given on the command line. Starting a new record.
```

## 工作原理

结束后再调用 `rec_add3` 会因记录器尚未启动而返回。若要接着积累已有库的内容，可在下次 `rec_start3` 时给出之前导出的 AIGER 文件。

子图记录库按局部功能收集实现，后续匹配可复用已经找到的结构。库和当前网络有独立的生命周期。

## 参数

```text
rec_stop3 [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先核对库代际、变量上限和初始化步骤。换库前保存需要保留的记录。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L119) · [`Abc_CommandRecStop3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1551)

处理函数中出现的符号 · [`Abc_NtkRecIsRunning3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1565) · [`Abc_NtkRecStop3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1570)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [术语表](../glossary.md)
