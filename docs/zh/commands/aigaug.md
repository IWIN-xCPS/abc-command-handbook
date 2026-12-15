# `aigaug`

[English](../../en/commands/aigaug.md)

在与反相图的不同位置随机选择变换，尝试生成同一电路的不同结构。

## 何时用

想试试相近的操作，可以看 [`rewrite`](rewrite.md)。

## 快速上手

这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。

## 工作原理

若要比较不同综合策略，可从同一输入分别运行 `resyn` 和 `compress`，记录各自的 `and`、`lev`，再用 `cec` 核对功能。

AIG 用二输入与节点和边上的反相位表示逻辑。两个局部实现共享子图时，替换一个锥能删掉的节点可能很少。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-z` | 切换是否在 aigaug 的重写中允许零收益替换 | 否 |
| `-Z` | 切换是否在 aigaug 的因式分解中允许零收益替换 | 否 |
| `-d file` | 记录增强过程中的随机综合决策，须指定文件名，如 test.csv | — |
| `-s num` | 设置随机增强使用的种子 | — |
| `-h` | 显示命令用法 | — |
| `-v` | **仅帮助列出**。切换详细输出 | 否 |

## 易错点

保留原始网络，比较 `and` 和 `lev`。组合优化结束后还要检查等价性。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L114) · [`Abc_CommandAIGAugmentation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L729)

处理函数中出现的符号 · [`Rwr_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L758) · [`Abc_NtkOrchRand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L759) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L827) · [`Abc_NtkObjNumMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L843) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L849)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [术语表](../glossary.md)
