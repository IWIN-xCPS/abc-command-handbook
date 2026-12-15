# `funenum`

[English](../../en/commands/funenum.md)

在受限的中间支持集和门数下枚举小函数的最小二输入门实现，观察门数增长能覆盖哪些函数。

![输入数和支撑上限 → 枚举二输入门实现 → 按最小门数统计覆盖情况](../figures/funenum.svg)

## 何时用

想看看在指定门数预算内能实现哪些小函数时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
funenum -I 3 -S 3 -M 3
```

## 工作原理

`-I` 决定目标函数的输入数，`-S` 限制中间函数的支持集。该上限至少应等于 `-I`，最多为 6。

精确综合把允许的节点类型、连接和目标函数编码成约束，寻找满足规模限制的实现。

## 参数

```text
funenum [-SIM num] [-trldmvph]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 中间函数的支持集大小上限 | 4 |
| `-I num` | 布尔函数的输入数 | 4 |
| `-M num` | 2 输入门的数量上限 | 32 |
| `-t` | 切换是否加入两个门的组合 | 否 |
| `-r` | 切换是否化简最后一层 | 否 |
| `-l` | 切换是否生成 L(f) 代替 C(f) | 否 |
| `-d` | 切换是否生成 D(f) 代替 C(f) | 否 |
| `-m` | 切换是否生成重数统计 | 否 |
| `-p` | 切换是否导出结果库中的公式和 AIG | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

声称最优前，要排除同一模型下所有更小规模。超时或改变门基会影响结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L83) · [`Abc_CommandFunEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1505)

处理函数中出现的符号 · [`Dtt_EnumerateLf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1507) · [`Dau_FunctionEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1508) · [`Dau_ConstructAigFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1509) · [`Gia_DumpAiger`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1592)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [术语表](../glossary.md)
