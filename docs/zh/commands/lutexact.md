# `lutexact`

[English](../../en/commands/lutexact.md)

给定 LUT 数量和宽度，搜索能实现目标真值表的网络。

![四输入与真值表 8000 → 首级 LUT₁ = a∧b∧c → 次级 LUT₂ = LUT₁∧d · 一个三输入 LUT 无法同时观察四个独立输入。第二级 LUT 将 r 和剩余的 d 合并。](../figures/lutexact.svg)

## 何时用

调节规模上限可研究小函数的实现成本。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
lutexact -N 4 -M 2 -K 3 8000
```

## 工作原理

以 `8000` 为例，可以先让一个三输入 LUT 计算 `a ∧ b ∧ c`，再用第二个 LUT 接入 `d`，得到四输入与函数。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
lutexact [-NMKTFUS <num>] [-Y string] [-P string] [-iaorfgckdsmpvh] <hex>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 输入变量数 | 0 |
| `-M <num>` | K 输入节点的数量 | 0 |
| `-K <num>` | 节点的扇入数 | 2 |
| `-T <num>` | 运行时间上限（秒） | 0 |
| `-F <num>` | 要尝试的随机函数数量 | unused |
| `-U <num>` | 随机函数中取值为 1 的最小项数 | unused |
| `-S <num>` | 配合 -F 生成随机函数时使用的随机种子 | 0 |
| `-Y <str>` | 对称函数的特征串 | unused |
| `-P <str>` | 指定变量排列，例如 `S44` 使用 `abcd_aef` | unused |
| `-i` | 切换增量求解 | 否 |
| `-a` | 切换 K = 2 时是否只使用与门 | 否 |
| `-o` | 切换附加优化 | 否 |
| `-r` | 切换是否综合单轨级联结构 | 否 |
| `-f` | 切换是否在级联映射中固定 LUT 输入 | 否 |
| `-g` | 切换是否使用 Gilles Audemard 和 Laurent Simon 开发的 Glucose 3.0 | 否 |
| `-c` | 切换是否使用 Armin Biere 等人的 CaDiCaL 2.2.0-rc1 | 否 |
| `-k` | 切换是否使用 Armin Biere 的 Kissat 4.0.2 | 否 |
| `-d` | 切换是否将分解后的网络写入 BLIF 文件 | 否 |
| `-s` | 切换静默模式，仅在找到解时输出消息 | 否 |
| `-m` | 切换是否寻找节点最少的解，节点数可小于 -M 指定值 | 否 |
| `-p` | 切换是否在最小化节点数时使用专门的置换方法 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L72) · [`Abc_CommandLutExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1509)

处理函数中出现的符号 · [`Exa7_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1511) · [`Exa8_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1512) · [`Exa8_ManExactSynthesisIter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1513) · [`Exa3_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1514) · [`Exa3_ManExactSynthesis2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1515)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
