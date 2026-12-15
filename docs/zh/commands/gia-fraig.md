# `&fraig`

[English](../../en/commands/gia-fraig.md)

对 GIA 结合仿真与 SAT 检查组合等价节点。增大冲突预算可在较难的局部比较上投入更多搜索。

![比较仿真签名 → u 与 v 能否不同 → 证明后才合并 · 找出一个满足赋值就能否定相等。本例仅仿真就已分开所有候选对，因此没有调用 SAT。](../figures/gia-fraig.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&fraig -v
&ps
```

输出示例

```text
Simulating 4 words for 10 rounds. SAT solving with 1000000 conflicts.
cst =      20  cls =      0  lit =      20  unused =      10  proof =     0
cst =       0  cls =      1  lit =       2  unused =      27  proof =     0
…
Time =     0.00 sec
pilot    : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

`Performed 0 SAT calls` 是因为仿真已经区分了所有候选对。此时即使提高冲突上限，也没有剩余的候选需要交给求解器。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&fraig [-JWRILDCNPMEO <num>] [-F filename] [-rmdckngxyzusopwqvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-J num` | 求解器类型 | 2 |
| `-W num` | 仿真字数 | 4; -u uses 2 |
| `-R num` | 仿真轮数 | 10 |
| `-I num` | 启用 -z 时控制扫描停止条件，其他情况下为迭代次数上限 | 2000 |
| `-L num` | 待考虑节点的最大层级 | 0 |
| `-D num` | 推测性归约的最大步数（启用 -z 时不使用） | 0 |
| `-C num` | 每个节点的最大冲突次数 | 1000000 |
| `-N num` | 回收求解器前的最少调用次数 | 500 |
| `-P num` | 生成仿真向量的迭代次数 | 100 |
| `-M num` | 调用旧版扫描器的节点数上限 | 0 |
| `-E num` | 启用 -z 时最大冲突次数为 min(C, E × gain^2)，0 表示使用 -C | 25000 |
| `-O num` | 启用 -u 时计算可观察性无关条件的最大扇出层数（0–32） | 3 |
| `-F file` | 导出主输出信息的文件名 | 无 |
| `-r` | 切换是否使用 AIG 重写 | 否 |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-d` | 切换是否使用双输出比较电路 | 否 |
| `-c` | 切换是否使用基于电路的求解器 | 否 |
| `-k` | 切换是否在 SAT 求解器中使用逻辑锥 | 否 |
| `-n` | 切换是否使用新实现 | 否 |
| `-g` | 切换是否使用另一种新实现 | 否 |
| `-x` | 切换是否使用另一种新实现 | 否 |
| `-y` | 切换是否使用另一种新实现 | 否 |
| `-z` | 切换是否使用缓存的局部证明进行扫描 | 否 |
| `-u` | 切换是否利用可观察性无关条件单轮消除常量（各关心立方项共享 -C 预算） | 否 |
| `-s` | 切换是否将等价关系导出到文件 | 否 |
| `-o` | 切换是否使用旧版 SAT 扫描器 | 否 |
| `-p` | 切换是否在运行旧版 SAT 扫描器时尝试证明 | 否 |
| `-w` | 切换更详细的信息输出 | 否 |
| `-q` | 切换是否为已初始化的边界比较电路记录映射 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L130) · [`Abc_CommandAbc9Fraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2858)

处理函数中出现的符号 · [`Cec4_ManSetParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2861) · [`Cec2_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2862) · [`Cec3_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2863) · [`Cec4_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2864) · [`Cec4_ManSimulateTest5`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L2865)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
