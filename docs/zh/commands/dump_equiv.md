# `dump_equiv`

[English](../../en/commands/dump_equiv.md)

比较两份 BLIF 的内部信号，写出跨网络的等价类。适合追踪同一逻辑的不同命名。

![两份 BLIF 网络 → 匹配内部节点函数 → 写出跨网络等价类](../figures/dump_equiv.svg)

## 何时用

改名之后找不到原来的信号时，用等价关系追踪对应的内部逻辑。

## 快速上手

```abc
dump_equiv examples/pilot.blif examples/pilot.blif matches.txt
```

生成文件 · `matches.txt`

输出示例

```text
Matched 10 vars by name.
```

## 工作原理

`Matched 10 vars by name` 表示按名字对齐了十个变量。要查看哪些内部信号在功能上对应，应打开示例的 `matches.txt`。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
dump_equiv [-C num] [-nvh] <file1.blif> <file2.blif> <file_dump_equiv.txt>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-n` | 启用按名称匹配主输入 | 是 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L111) · [`Abc_CommandDumpEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1336)

处理函数中出现的符号 · [`Abc_NtkDumpEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1338) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1380) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1383)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
