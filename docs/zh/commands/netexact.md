# `netexact`

[English](../../en/commands/netexact.md)

用配置串限制网络结构，为多个同输入规模的真值表共同搜索实现，考察输出间逻辑共享。

![真值表 E8 与 96 → 联合搜索可共享的逻辑 → 全加器的进位与和 · C 为多数位，S 为奇偶位。同时综合两个输出可复用内部节点。](../figures/netexact.svg)

## 何时用

多个输出共用输入时，看看它们能否共用一些门。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
netexact -C *222****** -E 10 E8 96
```

## 工作原理

`E8` 和 `96` 分别表示三输入多数与奇校验，可作为全加器的进位和求和输出。这里 `-E 10` 限制边数。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
netexact -C <str> [-ELNSTV <num>] <truth[0]> ... <truth[m-1]>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C <str>` | 配置字符串，无默认值 | — |
| `-E <num>` | 边数上限，默认不限 | — |
| `-L <num>` | 层数上限，默认不限 | — |
| `-N <num>` | 解的数量上限，默认为 1 | — |
| `-S <num>` | 随机种子，默认为 0 | — |
| `-T <num>` | 超时时间（秒），默认不限 | — |
| `-V <num>` | 输出详细程度，默认为 0 | — |
| `-v` | 源码 · 切换详细日志 | — |
| `-h` | 显示用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L78) · [`Abc_CommandNetExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2294)

处理函数中出现的符号 · [`Tn_ReadHexTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2296) · [`Tn_SolveProblem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2297) · [`Abc_TtIsHexDigit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2392)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
