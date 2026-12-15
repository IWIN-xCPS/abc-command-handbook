# `&gla`

[English](../../en/commands/gia-gla.md)

在各帧共用一份门级抽象表，用证明与反例逐步决定哪些逻辑必须保留。

![各帧共享一份门级表 → 分析证明与反例 → 跨帧细化保留的门](../figures/gia-gla.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&gla -F 3
```

输出示例

```text
GLA finished 3 frames and produced a 1-stable abstraction.  Time =     0.01 sec
```

## 工作原理

`3 frames` 表示已处理三帧。`1-stable` 描述抽象的稳定情况，不能据此认定原电路永久安全。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&gla [-FSCMDETRQPB num] [-AL file] [-fardmnscbpquwvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 展开帧数上限 | 0 |
| `-S num` | 起始帧，0 表示不指定 | 0 |
| `-C num` | SAT 求解器冲突次数上限，0 表示不启用 | 0 |
| `-M num` | 保留的学习子句数上限，0 表示不启用 | 1000 |
| `-D num` | 清理学习子句时的阈值增量 | 200 |
| `-E num` | 清理学习子句所用的百分比 | 70 |
| `-T num` | 近似超时时间（秒） | 0 |
| `-R num` | 抽象规模超过指定百分比时停止，取值 0 至 100 | 0 |
| `-Q num` | 细化时抽象规模超过指定百分比就停止，取值 0 至 100 | 0 |
| `-P num` | 重启前新增对象的百分比上限，取值 0 至 100 | 30 |
| `-B num` | 调用证明器或导出抽象前要求稳定的帧数 | 2 |
| `-A file` | 保存抽象模型（&gla -d）或抽象表（&gla -m）的文件名 | — |
| `-L file` | 日志文件名 | no logging |
| `-t` | 源码 · 切换终端变量选项 `fUseTermVars` | — |
| `-f` | 切换是否沿扇出方向传播蕴含关系 | 是 |
| `-a` | 切换是否通过增加一层门来细化 | 否 |
| `-r` | 切换是否使用改进的细化启发式方法 | 否 |
| `-d` | 切换是否将抽象模型写入文件 | 否 |
| `-m` | 切换是否将抽象表写入文件 | 否 |
| `-n` | 切换是否使用新算法 | 是 |
| `-s` | 切换是否跳过已证明的时间帧 | 否 |
| `-c` | 切换是否按 2 输入与门直接编码 CNF | 否 |
| `-b` | 切换是否在构造 CNF 时省去哈希 | 否 |
| `-p` | 切换是否从完整证明中提取不可满足核 | 否 |
| `-q` | 切换是否调用证明器 | 否 |
| `-u` | 切换是否在调用证明器前化简 | 否 |
| `-w` | 切换更详细的日志输出 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L106) · [`Abc_CommandAbc9Gla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1927)

处理函数中出现的符号 · [`Abs_ParSetDefaults`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L1932) · [`Gia_ManPerformGla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2151) · [`Gia_ManPerformGlaOld`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2153) · [`Abc_NtkWriteLogFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2157) · [`Gia_ManForEachPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2164)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
