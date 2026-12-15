# `&icec`

[English](../../en/commands/gia-icec.md)

检查两份电路能否互为逆映射。

![两个互逆候选电路 → 复合两者的映射 → 检查是否为恒等映射](../figures/gia-icec.svg)

## 何时用

核对组合接口的位序，确保串接后的位对应正确。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&icec forward.aig inverse.aig
```

## 工作原理

比较器将两个电路串接，再把还原的数据位与最初输入逐位比较。若有两边都用的控制位，程序假定它们排在各自输入列表的最前面。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&icec [-CT num] [-axvwh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-a` | 切换是否写出比较电路 | 否 |
| `-x` | 切换是否使用新求解器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-w` | 切换是否打印 SAT 求解器统计 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L121) · [`Abc_CommandAbc9ICec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3070)

处理函数中出现的符号 · [`Cec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3077) · [`Abc_CommandAbc9Cec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3127) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3143) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3149) · [`Gia_ManMiterInverse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3199)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
