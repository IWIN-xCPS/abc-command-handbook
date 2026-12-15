# `dc2`

[English](../../en/commands/dc2.md)

在当前结构哈希 AIG 上交替重写、重新因式分解与平衡，用一条命令观察多轮优化的累计效果。

![重写、因式分解、平衡 → 重写后允许零收益重写 → 零收益因式分解与重写 · 默认七步作用于同一个持续变化的图。Z 允许零收益变换，有机会为后续步骤暴露可复用的因子。](../figures/dc2.svg)

## 何时用

已运行 [`strash`](strash.md)，希望快速试一组组合优化时，从 `dc2 -v` 开始。若要单独调重写搜索范围或因式分解的割大小，分别用 [`drw`](drw.md) 和 [`drf`](drf.md)。

## 快速上手

```abc
read examples/pilot.blif
strash
dc2 -v
print_stats
```

沿着 `lev` 一列看。`Starting` 是 20 个 AND、7 层。第一次 `Balance` 降至 4 层，第一次 `RewriteZ` 回到 5 层，最后仍有 20 个 AND。哪一轮使深度变化，从最终统计里看不出来。

```abc
read examples/pilot.blif
strash
dc2 -b -v
print_stats
```

从原输入重跑，数出三行 `Balance`。第二次平衡仍是 5 层，最后一次才回到 4 层。两种配置的最终节点数都是 20。

## 工作原理

### 每一轮在找什么

重写在小片逻辑上查找等价的库结构。重新因式分解从一片逻辑的真值表提取可共享的因子。平衡重新安排结合顺序，缩短串行依赖。三者依次修改同一张图，因此本轮新产生的子表达式会改变下一轮能复用的节点。

| 顺序 | 默认阶段 | 目的 |
|---|---|---|
| 1–3 | `Rewrite → Refactor → Balance` | 先找省节点的结构，再调整深度。 |
| 4–5 | `Rewrite → RewriteZ` | 在平衡后的图上再试，第二次允许零增益替换。 |
| 6–7 | `RefactorZ → RewriteZ` | 两类搜索都允许零增益替换。 |

`-b` 在第 5、7 阶段后各插入一次平衡。`Z` 表示允许净省 0 个 AND。例如把 `(a ∧ b) ∧ (c ∧ d)` 改成 `((a ∧ b) ∧ c) ∧ d`，假设中间项没有其他用户，仍是 3 个 AND，但等时到达时深度从 2 变 3。这解释了为什么要同时观察 `and` 与 `lev`。

## 参数

`dc2 [-blfpvh]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-b` | 关 | 在后半程额外平衡两次。默认仍执行一次平衡。 |
| `-l` | 关 | 开启层级更新与约束，第一轮重写仍关闭它。 |
| `-f` | 开 | 控制重写时是否维护显式扇出信息。 |
| `-p` | 关 | 用翻转活动估计筛选重写候选。 |
| `-v` | 关 | 逐阶段打印规模与层数。 |
| `-h` | — | 显示用法。 |

## 易错点

- [`compress2`](compress2.md) 是 `abc.rc` 中的脚本别名。`dc2` 内部直接调用 DAR 的 `Dar_ManCompress2`，阶段、默认值和实现都各自独立。
- `-l` 不能保证整套流程保持初始深度。`-p` 的估计也不能代替映射后的功耗分析。
- 若日志出现 `Command has failed.`，即使命令返回 0 也应停止使用该轮结果。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L118)
- [Abc_CommandDc2 检查输入、解析开关并替换网络](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1695-L1764)
- [Abc_NtkDC2 转换 AIG 并调用 DAR](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1821-L1840)
- [Dar_ManCompress2 设置各轮参数和执行顺序](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L235-L331)
- [重写前估计活动率](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darCore.c#L92-L106)
- [候选的代价与功耗筛选](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darLib.c#L950-L971)
- 算法背景见 [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf)。
