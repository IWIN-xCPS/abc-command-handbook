# `&vta`

[English](../../en/commands/gia-vta.md)

允许同一个门在不同帧分别保留或抽象。适合检查单输出时序电路中依赖关系随时间变化的情形。

![展开状态转移逻辑 → 追踪各帧的依赖关系 → 逐帧保留不同的门](../figures/gia-vta.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&vta -F 3
```

输出示例

```text
The ratio of abstracted objects is less than 0 % in frame 1.  Time =     0.00 sec
```

## 工作原理

本例虽请求 3 帧，却在第 1 帧报告抽象对象比例。检查实际停止信息，不能从 `-F` 推断已完成的帧数。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&vta [-FSPCLDETR num] [-A file] [-tradvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 展开帧数上限 | 0 |
| `-S num` | 起始帧，0 表示不指定 | 0 |
| `-P num` | 提取不可满足核时使用的先前帧数 | 4 |
| `-C num` | SAT 求解器冲突次数上限，0 表示不启用 | 0 |
| `-L num` | 保留的学习子句数上限，0 表示不启用 | 1000 |
| `-D num` | 清理学习子句时的阈值增量 | 200 |
| `-E num` | 清理学习子句所用的百分比 | 70 |
| `-T num` | 近似超时时间（秒） | 0 |
| `-R num` | 被抽象对象的最低百分比，取值 0 至 100 | 0 |
| `-A file` | 导出抽象模型的文件名 | "vabs.aig" |
| `-t` | 切换是否使用终端变量 | 否 |
| `-r` | 切换是否在起始帧之后回退 | 否 |
| `-a` | 切换是否通过增加一层门来细化 | 否 |
| `-d` | 切换是否将抽象模型写入文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L107) · [`Abc_CommandAbc9Vta`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2231)

处理函数中出现的符号 · [`Abs_ParSetDefaults`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2235) · [`Gia_VtaPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L2395)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
