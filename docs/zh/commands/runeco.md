# `runeco`

[English](../../en/commands/runeco.md)

依据实现、规格和候选信号权重计算 ECO 补丁函数。该接口面向 2017 ICCAD 竞赛数据格式。

![实现、规格与信号权重 → 按代价选择取信号的位置 → 生成 ECO 补丁函数](../figures/runeco.svg)

## 何时用

已有原实现、修改后的规格和候选信号代价，想寻找局部补丁时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
runeco impl.v spec.v weights.txt
```

## 工作原理

补丁函数的输入可以取自实现中已有的信号，权重描述选用它们的代价。`-u` 把各项代价统一，便于研究权重对选择的影响。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
runeco [-T num] [-criuvwh] <implementation> <specification> <weights>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T num` | 超时时间，单位为秒 | 0 |
| `-c` | 切换检查问题是否有解 | 否 |
| `-r` | 切换随机置换支持集变量 | 否 |
| `-i` | 切换使用主输入作为支持集变量 | 否 |
| `-u` | 切换使用单位权重 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L100) · [`Abc_CommandRunEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L153)

处理函数中出现的符号 · [`Acb_NtkRunEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L155)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
