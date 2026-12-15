# `&rrr2`

[English](../../en/commands/gia-rrr2.md)

用内置 SAT 路径试验冗余消除与重代入。此构建只接受单个工作线程，末轮可保留面积和深度都不增加的改善。

![单线程 SAT 求解 → 测试删除与信号复用 → 同时检查面积和深度](../figures/gia-rrr2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&rrr2 -T 2
&ps
```

输出示例

```text
i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

默认在核心搜索前后各运行一次 `dc3`。要估计这些附加步骤的影响，可在相同输入上用 `-f -p` 同时关闭它们，再比较节点数和层数。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&rrr2 [-XYZNJKLBDRWTCGVPOAQSFHEMIU num] [-abcdefghpru]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-X num` | 优化方法 | 5 |
| `-Y num` | 优化流程 | 0 |
| `-Z num` | 分区方式 | 0 |
| `-N num` | 通过重启或分区创建的任务数 | 1 |
| `-J num` | 线程数 | 1 |
| `-K num` | 最大分区大小（0 表示不分区） | 0 |
| `-L num` | 最小分区大小 | 0 |
| `-B num` | 最大并行分区数 | 1 |
| `-D num` | 节点与新增扇入间的最大距离（0 表示不限） | 0 |
| `-R num` | 随机数生成器种子 | 0 |
| `-W num` | 仿真字数 | 10 |
| `-T num` | 超时时间，以秒计（0 表示不限） | 0 |
| `-C num` | 冲突数上限（0 表示不限） | 1000 |
| `-G num` | 扇入代价函数（-1 表示随机） | -1 |
| `-V num` | 调度器输出详细程度（2 额外显示 SAT 编码和求解用时） | 0 |
| `-P num` | 分区器输出详细程度 | 0 |
| `-O num` | 优化器输出详细程度 | 0 |
| `-A num` | 分析器输出详细程度 | 0 |
| `-Q num` | 仿真器输出详细程度 | 0 |
| `-S num` | SAT 求解器输出详细程度 | 0 |
| `-F num` | 清理模式（0 达到不动点，1 单轮清扫，2 选择性清理） | 2 |
| `-H num` | 每个目标连续无改善的尝试次数（-1 表示不限） | 4 |
| `-E num` | 每个目标按排名保留的候选数（0 表示全部） | 32 |
| `-M num` | 允许的层数增长百分比（-1 表示不限） | 0 |
| `-I num` | 选择性重试前的初始 SAT 冲突预算（0 表示关闭） | 0 |
| `-U num` | 初始 SAT 窗口深度（0 使用完整上下文） | 0 |
| `-a` | 使用基于 BDD 的 CSPF 分析器 | 否 |
| `-b` | 使用基于 BDD 的 MSPF 分析器 | 否 |
| `-c` | 切换直接编码多输入与门的子句 | 是 |
| `-d` | 确保执行结果可复现 | 是 |
| `-e` | 导入分区改动后依次执行 c2rs 和 dc2 | 否 |
| `-f` | 切换保持层数的 dc3 预处理 | 是 |
| `-g` | 舍弃增加代价的改动 | 是 |
| `-h` | 显示命令用法 | — |
| `-p` | 切换面积和层数均不增加的 dc3 最终优化 | 是 |
| `-r` | 恢复先前策略的默认值（应放在自定义参数之前） | — |
| `-u` | 切换基于可观察性的反例泛化 | 是 |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L146) · [`Abc_CommandAbc9Rrr2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4173)

处理函数中出现的符号 · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4337) · [`Gia_ManXorNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4415) · [`Gia_ManMuxNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4415) · [`Gia_ManBufNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4415) · [`Gia_ManDc3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L4420)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
