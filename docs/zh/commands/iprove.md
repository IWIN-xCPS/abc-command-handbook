# `iprove`

[English](../../en/commands/iprove.md)

在组合差异电路上结合改写与 SAT 求解。若输出表示蕴含违例，无解即可证明蕴含成立。

![检验 a∧b ⇒ a∨b → 求解 (a∧b) ∧ ¬(a∨b) → 无解即证明蕴含成立](../figures/iprove.svg)

## 何时用

示例准备步骤 · [`miter`](miter.md)

## 快速上手

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
iprove
```

输出示例

```text
UNSATISFIABLE  Time =     0.01 sec
```

## 工作原理

第一路为 `a ∧ b`，第二路为 `a ∨ b`。要触发蕴含违例，必须同时满足 `a` 和 `¬a`，所以本例无解。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
iprove [-NCFGMI num] [-L file] [-rfbvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 最大迭代次数 | 6 |
| `-C num` | 差异电路求解的初始冲突次数上限 | 5000 |
| `-F num` | FRAIG 化简的初始冲突次数上限 | 2 |
| `-G num` | FRAIG 冲突预算的增长倍数 | 8 |
| `-M num` | 差异电路最后一次求解的冲突次数上限 | 0 |
| `-I num` | 所有 SAT 调用累计的子句检查次数上限 | 0 |
| `-L file` | 日志文件名 | no logging |
| `-r` | 切换逻辑改写 | 是 |
| `-f` | 切换 FRAIG 化简 | 是 |
| `-b` | 切换是否使用 BDD | 否 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L111) · [`Abc_CommandIProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L619)

处理函数中出现的符号 · [`Abc_NtkIvyProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L627) · [`Prove_ParamsSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L631) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L747) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L749) · [`Abc_NtkVerifySimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L758)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
