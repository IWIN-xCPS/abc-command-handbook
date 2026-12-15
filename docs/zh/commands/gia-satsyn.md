# `&satsyn`

[English](../../en/commands/gia-satsyn.md)

尝试用 SAT 求解器为电路中的一小块逻辑寻找替代实现。

## 何时用

想试试相近的操作，可以看 [`&syn2`](gia-syn2.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

理想的替代电路要对每组输入都给出相同的输出。这里没有生成替代电路，看到 `Transformation has failed` 时原图不会变小。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 接收窗口节点上限，后端未实现 | 0 |
| `-T <num>` | 接收秒数，0 表示不限时。后端未实现 | 0 |
| `-a` | 切换使用异或节点 | 否 |
| `-f` | 切换附加功能 | 否 |
| `-v` | 切换优化摘要输出 | 否 |
| `-h` | 显示命令用法 | — |
| `-O <num>` | **仅帮助列出**。窗口输出数量 | 0 |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L151) · [`Abc_CommandAbc9SatSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5131) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaSatSyn.c#L48-L52)

处理函数中出现的符号 · [`Gia_ManSyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L5133)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [术语表](../glossary.md)
