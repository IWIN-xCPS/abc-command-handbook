# `&posplit`

[English](../../en/commands/gia-posplit.md)

对性质输出所依赖的一部分变量取余因子，把不同赋值下的性质拆开检查。

![性质支撑集 → 固定选定变量 → 拆分为不同条件下的性质](../figures/gia-posplit.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read property.aig
&posplit -N 2
```

## 工作原理

对一个非恒定的性质输出使用 `-N 2`，两位变量有四种赋值。用 `-v` 查看实际生成了多少个余因子输出。

划分把大问题切成较小的锥或分区。跨区共享节点和边界信号决定各分区怎样重新连接。

## 参数

```text
&posplit [-N num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 随机选取的余因子分解变量数 | 5 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留分区到原网表的对应关系。分区验证的结论依赖边界假设。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L163) · [`Abc_CommandAbc9Posplit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4354)

处理函数中出现的符号 · [`Aig_ManSplit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4356) · [`Gia_ManToAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4390) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4392) · [`Gia_ManFromAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4395)

[`print_io`](print_io.md) · [`print_stats`](print_stats.md) · [`cec`](cec.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
