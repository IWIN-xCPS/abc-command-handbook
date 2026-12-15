# `&transtoch`

[English](../../en/commands/gia-transtoch.md)

多次改变搜索起点，尝试找到更小的组合电路。

## 何时用

想试试相近的操作，可以看 [`&transtoch2`](gia-transtoch2.md)。

## 快速上手

这个命令可能导致 ABC 退出，请先保存设计并避免在当前会话试跑。

## 工作原理

每轮搜索都依赖 `&transduction` 产生新图。若没有生成新图，流程可能中断。可以先看 `&transtoch2` 的限时示例。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 重启次数 | 0 |
| `-M num` | 执行 if、mfs2 和 strash 这一跳转流程的次数 | 10 |
| `-R num` | 随机种子 | 0 |
| `-P num` | 线程数 | 1 |
| `-V num` | 输出详细程度 | 1 |
| `-m` | 切换为 MSPF 代替 CSPF | 是 |
| `-g` | 切换 ResubShared 模式 | 是 |
| `-r` | 切换是否在找到新的最小值时重置跳转计数 | 是 |
| `-z` | 切换为用 drf -z 替代 if、mfs2 和 st 完成跳转 | 否 |
| `-f` | 切换为用 drf -z 替代 &dc2 进行迭代 | 否 |
| `-t` | 在真值表与 BDD 之间切换 | 否 |
| `-s` | 切换是否从规模最小的候选开始 | 否 |
| `-o` | 切换是否从给定 AIG 开始 | 否 |
| `-n` | 切换输出换行 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L144) · [`Abc_CommandAbc9TranStoch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3558) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaTranStoch.c#L155)

处理函数中出现的符号 · [`Gia_ManTranStoch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3560) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3664)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [术语表](../glossary.md)
