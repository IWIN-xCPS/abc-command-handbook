# `&eslim2`

[English](../../en/commands/gia-eslim2.md)

高投入搜索局部替换，默认在深度限制下减小面积。非零迭代数让搜索使用冲突预算。

![深度预算 → 搜索局部替代结构 → 比较可行方案的面积](../figures/gia-eslim2.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&eslim2 -D 1 -I 2
```

输出示例

```text
eSLIM2: budget 1800 s, seed 1
eSLIM2: nodes 20 -> 19, levels 7 -> 4, 0.049 s, 2 iterations; iteration limit.
Interrupted synthesis queries: 0; relation attempts: 0
```

## 工作原理

`-S` 限制一次尝试替换的门数，`-R` 设置共享总预算的运行次数。把 `-R` 加倍不会把 `-T` 指定的总时间也加倍。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
&eslim2 [-0] [-1 <num>] [-ABCDEFGHIJLMNPQRSTUVWXYZyz <num>] [-K <seconds,...>] [-O <prefix>] [-abcdefghijklmnopqrstuvwx]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A <num>` | 模式 0、1 编码，0 通用，1 引脚有序，2 或 3 引脚和门均有序 | 3 |
| `-B <num>` | 模式 0、1 每种规模的基础综合毫秒预算，0 沿用原分配 | 5 |
| `-C <m> [n]` | 关系回退路径的扇出限制为 m 层，可另限扇入 n 层 | unbounded |
| `-D <num>` | 延迟模式，0 优化面积，1 在深度约束下优化面积，2 先面积后深度，3 优化深度 | 1 |
| `-E <num>` | 每个割增加的已有因子数，0 到 8，受 -z 约束 | 3 |
| `-F <num>` | 局部上下文的扇入层数，0 到 64 | 24 |
| `-G <num>` | 局部上下文的扇出层数，0 到 64 | 24 |
| `-H <num>` | 局部上下文的门数上限，1 到 16384 | 4096 |
| `-I <num>` | 每次运行最大迭代数，0 表示不限 | 0 |
| `-J <num>` | AIG 重写策略，0 到 6 | 5 |
| `-K <seconds,...>` | 严格递增的检查点时间，最大值为 -T，须配合 -O | — |
| `-L <num>` | 模式 1 以输入层数的百分比限定保护的深度收益，0 关闭 | 80 |
| `-M <num>` | 初始面积阶段的预算百分比，0 到 90 | 0 |
| `-N <num>` | 随机种子 | 1 |
| `-O <prefix>` | 在继续搜索的同时保存 AIG 检查点和 JSON 计时信息 | — |
| `-P <num>` | 扩展节点的概率 | 0.50 |
| `-Q <num>` | 综合 SAT 引擎，0 到 5 是 CaDiCaL 设置，6 是 Glucose3 | 6 |
| `-R <num>` | eSLIM2 与中间处理的运行次数 | 1 |
| `-S <num>` | 候选子电路的最大规模 | 5 |
| `-T <num>` | 总时间预算，单位为秒，允许小数 | 1800 |
| `-U <num>` | 每个上下文的关系 SAT 秒数，允许小数 | 1 |
| `-V <num>` | 输出详细程度 | 1 |
| `-W <m> <n>` | 至多选取 m 个各含 n 个节点的窗口 | automatic with -Z > 1 |
| `-X <num>` | 深度优化允许额外使用的最大门数 | 0 |
| `-Y <num>` | 局部上下文的输入上限，2 到 1024 | 256 |
| `-Z <num>` | 最大工作核心数，1 使用串行搜索 | 1 |
| `-a` | 切换在图改变前缓存完整局部关系 | 否 |
| `-b` | 切换用采样见证做早期最优性检查和关系 SAT | 是 |
| `-c` | 切换是否优先选择关键路径上的节点 | 否 |
| `-d` | 切换模式 1 中等面积替换保持当前深度 | 否 |
| `-e` | 切换模式 1 的深度约束紧凑编码 | 是 |
| `-f` | 切换是否向前扩展根节点 | 是 |
| `-g` | 切换对采样见证使用快速门求值与格雷码遍历 | 是 |
| `-h` | 显示命令用法 | — |
| `-i` | 切换循环内重写和最终处理 | 是 |
| `-j` | 切换模式 1 面积搜索后减少替换深度 | 否 |
| `-k` | 切换模式 0、1 缓存已证最小替换 | 是 |
| `-l` | 切换在模式 1 全程保持初始深度限制 | 否 |
| `-m` | 切换针对两输入门的冗余多路选择子句 | 否 |
| `-n` | 切换小规模精确枚举，至多 6 输入用三个与门，7 到 10 输入用两个 | 是 |
| `-o` | 切换跳过已证面积和所有输出到达时间均最优的割 | 是 |
| `-p` | 切换模式 1 中对已缓存替换做等价输入置换 | 否 |
| `-q` | 切换关系 SAT 调优，停用预处理和幸运阶段 | 是 |
| `-r` | 切换有界局部关系 | 是 |
| `-s` | 切换用先前拒绝的门填充子电路 | 否 |
| `-t` | 切换使用禁忌表 | 是 |
| `-u` | 切换模式 0、1 中的反例细化 | 是 |
| `-v` | 切换是否穷举布尔关系并在必要时回退到 SAT | 否 |
| `-w` | 切换保持割输出的 MFFC 扇入扩展 | 否 |
| `-x` | 切换模式 0、2、3 使用异或门，模式 1 拒绝异或 | 否 |
| `-y <num>` | 优先选取的割输出数，取 1 到 16，0 表示常规选择 | 0 |
| `-z <num>` | 包括因子在内的割输入上限，2 到 16 | 10 |
| `-0` | 切换是否根据启发式条件提前停止 | 是 |
| `-1 <num>` | 重试或加大搜索力度前，每个根节点评估的割数 | 100 |
| `-/` | 查看完整帮助 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L83) · [`Abc_CommandAbc9eSLIM2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2172)

处理函数中出现的符号 · [`Es_ReadUnsigned`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2184) · [`Es2_ReadNonnegativeInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2301)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
