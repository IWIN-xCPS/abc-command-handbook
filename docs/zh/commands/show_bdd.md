# `show_bdd`

[English](../../en/commands/show_bdd.md)

将输出函数的全局二元决策图交给外部程序显示。先在小输入集上验证变量顺序。

![输出函数 → 构建全局 BDD → 外部查看决策图](../figures/show_bdd.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_truth 8
show_bdd
```

## 工作原理

每个决策点按变量的 0 和 1 分支选择后继。变量次序会显著影响图的规模。

图形视图把网络对象与依赖关系投影成节点和边。适合从输出反向追踪小逻辑锥。

## 参数

```text
show_bdd [-cgrwh] <node>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换绘制含反相边的 BDD | 否 |
| `-g` | 切换是否显示主输出的全局 BDD | 否 |
| `-r` | 切换是否动态重排变量 | 是 |
| `-w` | 切换打印节点 BDD 各层宽度分布 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

检查本地渲染器和图形环境。先缩小范围，避免把整张大图交给布局器。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L123) · [`Abc_CommandShowBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2031)

处理函数中出现的符号 · [`Abc_NodeShowBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2035) · [`Abc_NtkShowBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2036) · [`Abc_NtkBddDecExplore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2037) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2072) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2091)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read_truth`](read_truth.md) · [术语表](../glossary.md)
