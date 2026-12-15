# `&abs`

[English](../../en/commands/gia-abs.md)

用增量 SAT 在有界深度内选择需要保留的寄存器。默认保留原图，指定 `-d` 才将抽象模型放回 GIA 工作区。

![有界展开 → 用 SAT 选择保留的寄存器 → -d 才替换成抽象模型](../figures/gia-abs.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&abs -F 3
```

输出示例

```text
abs2 abstraction: 2/2 concrete registers; bug-free depth 3; 0.002 seconds.
```

## 工作原理

示例的 `2/2 concrete registers` 表示两位状态都保留下来。`bug-free depth 3` 只描述已经检查到的深度。

把部分内部信号当成自由输入，会放宽可走的状态转移。精化把反例相关的逻辑重新放回模型。

## 参数

```text
&abs [-FTCSMLKAJRNDQH <num>] [-O <file>] [-prdkmjquvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F <num>` | 最后检查的 BMC 深度（含该深度），-1 表示不限 | 20 |
| `-T <num>` | 实际经过时间上限（秒），0 表示不限 | 60 |
| `-C <num>` | 单次查询的冲突次数上限，达到上限结束会话，0 表示不限 | 0 |
| `-S <num>` | 达到深度上限后要求保持稳定的深度数 | 0 |
| `-M <num>` | SAT 模式，0 为默认，1 为聚焦，2 为基础，3 至 8 为实验模式 | 2 |
| `-L <num>` | 前缀缓存，0 关闭，1 为扁平缓存，2 为共享守卫变量 | 0 |
| `-K <num>` | 真值表割大小，0 关闭，允许 3 至 6 个叶节点 | 4 |
| `-A <num>` | 非活动守卫变量的处理，0 自由，1 优先取假，2 假定为假 | 0 |
| `-J <num>` | 开始紧凑编号 SAT 变量的深度，0 表示关闭 | 0 |
| `-R <num>` | 每证明指定数量的深度就化简一次，0 关闭，与 -M 3 不兼容 | 0 |
| `-N <num>` | 反例驱动抽象（CBA）的顺序，0 为自然顺序，1 为逆序，2 按深度，3 按面积 | 0 |
| `-D <num>` | 定向 CNF 编码，0 关闭，1 用于逻辑门，2 用于逻辑门和寄存器 | 0 |
| `-Q <num>` | 归结割模式，0 关闭，1 至 5 为实验模式 | 0 |
| `-H <num>` | 假设顺序，0 为自然顺序，1 为逆序，2 为旧的优先，3 为新的优先 | 0 |
| `-O <file>` | 将抽象模型写为 AIGER 文件 | 无 |
| `-p` | 切换基于证明的剪枝 | 是 |
| `-r` | 切换是否从已有寄存器抽象表开始 | 否 |
| `-d` | 切换是否用抽象模型替换 & 工作区的 AIG | 否 |
| `-k` | 切换多路选择器和与门割的按需 CNF 编码 | 是 |
| `-m` | 切换是否添加多路选择器的共识子句 | 否 |
| `-j` | 切换是否从开始就对 SAT 变量紧凑编号 | 否 |
| `-q` | 切换带守卫的查询，启用时关闭原生查询 | 否 |
| `-u` | 切换原生查询，启用时关闭带守卫的查询 | 是 |
| `-v` | 切换是否按深度输出统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在原模型上重放抽象反例。若轨迹不可复现，找出被抽掉的相关约束再精化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L98) · [`Abs2_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L44)

处理函数中出现的符号 · [`Abs2_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L50) · [`Gia_ManConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L110) · [`Abs2_ManCheckZeroInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L115) · [`Abs2_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L121) · [`Abs2_ManDerive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L144)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
