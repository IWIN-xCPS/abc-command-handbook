# `mux_struct`

[English](../../en/commands/mux_struct.md)

尝试重新组织多路选择器的连接结构。

## 何时用

在旧脚本里看到这条命令时，先确认有没有生成新的多路选择器结构。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

可把普通 AIG 用 `&get` 送入 GIA，再尝试 `&blut -K 4`。后者默认启用多路器重构，附加 `-m` 会把它关闭。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L105) · [`Abc_CommandMuxStruct`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L275)

处理函数中出现的符号 · [`Abc_NtkMuxRestructure`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L281)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [术语表](../glossary.md)
