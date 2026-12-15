# `show`

[English](../../en/commands/show.md)

将网络结构交给 DOT 和外部查看器显示。只想保存图形数据时可用 write_dot。

![网络节点 → 生成 DOT 图 → 外部电路视图](../figures/show.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
show
```

## 工作原理

沿边从目标输出向输入回溯，观察多个分支是否回到同一共享节点。

图形视图把网络对象与依赖关系投影成节点和边。适合从输出反向追踪小逻辑锥。

## 参数

```text
show [-srgfdih]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-r` | 切换节点逆序排列 | 是 |
| `-s` | 切换时序网络可视化 | 否 |
| `-g` | 切换在映射网络中打印门名 | 否 |
| `-f` | 切换绘制触发器依赖图 | 否 |
| `-d` | 切换保留用于生成 .ps 的 .dot 文件 | 否 |
| `-i` | 切换使用原始 AIG 对象编号作为节点标签 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

检查本地渲染器和图形环境。先缩小范围，避免把整张大图交给布局器。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L122) · [`Abc_CommandShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1943)

处理函数中出现的符号 · [`Abc_NtkShow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1953) · [`Abc_NtkShowFlopDependency`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1954)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
