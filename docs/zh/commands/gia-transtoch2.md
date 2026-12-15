# `&transtoch2`

[English](../../en/commands/gia-transtoch2.md)

在单线程中反复尝试随机化的 transduction 优化，可为组合图附加外部无关条件。

![组合图 → 随机尝试等价改接 → 在单线程内反复搜索](../figures/gia-transtoch2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&transtoch2 -t -o -M 0 -N 1 -T 1
&ps
```

输出示例

```text
*begin starting point 0: #nodes =    20
*                ite 0 : #nodes =    20
*  res  0              : #nodes =    20
…
best: 20
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

单线程逐次评估候选时，先固定输入和预算，比较每轮最好结果是否还在改善。示例用 `-o` 从当前图出发，`-t` 采用真值表，`-T 1` 设定一秒软预算。外部无关条件文件可省略。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&transtoch2 [-NMRVCBT num] [-mgrzftbsonqlh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 重启次数 | 0 |
| `-M num` | 执行 if、mfs2 和 strash 这一跳转流程的次数 | 10 |
| `-R num` | 随机种子 | 0 |
| `-V num` | 输出详细程度 | 1 |
| `-C num` | 每个目标允许的高开销内部扇入尝试次数，0 表示不限 | 0 |
| `-B num` | CSPF 闭包前每轮的 MSPF 重启次数，0 表示不限 | 0 |
| `-T num` | 非强制时间预算，单位为秒，0 表示不限 | 0 |
| `-m` | 切换为 MSPF 代替 CSPF | 是 |
| `-g` | 切换 ResubShared 模式 | 是 |
| `-r` | 切换是否在找到新的最小值时重置跳转计数 | 是 |
| `-z` | 切换为用 drf -z 替代 if、mfs2 和 st 完成跳转 | 否 |
| `-f` | 切换为用 drf -z 替代 &dc2 进行迭代 | 否 |
| `-t` | 强制用真值表，最多 16 个输入 | — |
| `-b` | 强制用 BDD，默认在输入数不超过 12 时用真值表，更多时用 BDD | — |
| `-s` | 切换是否从规模最小的候选开始 | 否 |
| `-o` | 切换是否从给定 AIG 开始 | 否 |
| `-n` | 切换输出换行 | 否 |
| `-q` | 启用 MSPF 时混合尝试 CSPF | 否 |
| `-l` | 所有阶段尝试局部扇入并执行 MSPF 清理 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L143) · [`Abc_CommandAbc9TranStoch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3707)

处理函数中出现的符号 · [`Gia_ManTranStoch2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3709) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3855) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3879) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3888)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
