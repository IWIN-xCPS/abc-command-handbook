# `andexact`

[English](../../en/commands/andexact.md)

用二输入门精确合成目标函数，`-a` 限定只使用与门。

![十六进制函数 8000 → -a 限定只用与门 → 目标 a∧b∧c∧d](../figures/andexact.svg)

## 何时用

使用三输入真值表 `80` 时可能异常退出。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
andexact -N 4 -M 3 8000
```

## 工作原理

四变量函数需要 16 位真值表，因此使用四位十六进制数。`8000` 只在四个输入全为 1 时取真。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
andexact [-NMTSH <num>] [-Y str] [-iadmsvh] <hex>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 输入变量数 | 0 |
| `-M <num>` | 二输入节点数 | 0 |
| `-T <num>` | 运行时间上限（秒） | 0 |
| `-S <num>` | 配合 -F 生成随机函数时使用的随机种子 | 0 |
| `-H <num>` | 独热（1-hot）编码算法，0 为朴素编码，1 为 seq，2 为 bim，3 为 cmd | 1 |
| `-Y <str>` | 对称函数的特征串 | unused |
| `-i` | 切换增量 SAT 求解（针对最小项的反例引导抽象细化） | 否 |
| `-a` | 切换 K = 2 时是否只使用与门 | 否 |
| `-d` | 切换是否将分解后的网络写入 BLIF 文件 | 否 |
| `-s` | 切换静默模式，仅在找到解时输出消息 | 否 |
| `-m` | 切换是否寻找节点最少的解，节点数可小于 -M 指定值 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L75) · [`Abc_CommandAndExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1805)

处理函数中出现的符号 · [`Exa9_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1807) · [`Exa9_ManExactSynthesisIter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1808) · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1812) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1918)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
