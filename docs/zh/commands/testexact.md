# `testexact`

[English](../../en/commands/testexact.md)

读取精确综合解文件并运行内置检查，适合核验保存的候选实现。

![解文件 8-2-1.bool → 读取目标函数与 LUT 预算 → 检查已存实现 · 文件名编码真值表 8、LUT 宽度 2 和一个节点。需要对四种输入逐行核验保存的电路。](../figures/testexact.svg)

## 何时用

拿到一个精确综合工具保存的解文件后，先检查候选实现。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
testexact 8-2-1.bool
```

## 工作原理

程序从文件名开头解析目标真值表、LUT 输入数和节点数。`8-2-1.bool` 对应一个二输入与门，可用节点行 `C1000ab` 后接一个空行描述。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
testexact <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L79) · [`Abc_CommandTestExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2446)

处理函数中出现的符号 · [`Zyx_TestExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2448)

[`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
