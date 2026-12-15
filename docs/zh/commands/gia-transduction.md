# `&transduction`

[English](../../en/commands/gia-transduction.md)

尝试重新连接组合逻辑中可以改变的部分，同时保持电路输出不变。

## 何时用

读优化脚本时，留意这一步是否真的产生了新图。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

如果看到 `Transformation has failed`，说明没有得到新图。此时 `&ps` 显示的仍是原电路。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T num` | transduction 变换类型 | 1 |
| `-S num` | 扇入排序方式 | 0 |
| `-I num` | 打乱主输入顺序的随机种子，0 表示不打乱 | 0 |
| `-P num` | 脚本参数 | 0 |
| `-R num` | 随机设置所有参数的种子，0 表示不随机设置 | 0 |
| `-V num` | 输出详细程度 | 2 |
| `-t` | 在真值表与 BDD 之间切换 | 否 |
| `-m` | 切换为 MSPF 代替 CSPF | 否 |
| `-n` | 切换输出换行 | 否 |
| `-l` | 切换保持层级的优化 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L142) · [`Abc_CommandAbc9Transduction`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3391) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaTransduction.cpp#L149-L166)

处理函数中出现的符号 · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3490) · [`Gia_ManTransductionTt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3505) · [`Gia_ManTransductionBdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3507)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [术语表](../glossary.md)
