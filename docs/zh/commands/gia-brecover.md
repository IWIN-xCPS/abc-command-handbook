# `&brecover`

[English](../../en/commands/gia-brecover.md)

用 SAT 扫描在当前实现中恢复分层规格的逻辑边界。先把实现读入 GIA，再传入含边界缓冲器的规格文件。

![规格中的边界缓冲器 → 对实现做 SAT 扫描 → 恢复匹配边界](../figures/gia-brecover.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read impl.aig
&brecover spec.aig
```

## 工作原理

关闭最终等价检查后，即使日志出现 `Success`，补丁的等价性也仍然未知。保留原图以便独立验证。帮助首行的 `-I` 与双文件用法在本版不适用。解析器只接受一个规格文件。检查失败后也应检查当前图是否已被替换。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&brecover [-C num] [-keovh] <spec.aig>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |
| `-C num` | 每个节点的最大冲突次数 | 1000000 |
| `-k` | 切换是否在 SAT 求解器中使用逻辑锥 | 否 |
| `-e` | 切换是否检查结果等价性 | 是 |
| `-o` | 切换是否在详细模式下检查边界外逻辑的等价性 | 是 |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L134) · [`Abc_CommandAbc9BRecover`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4277)

处理函数中出现的符号 · [`Cec4_ManSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4279) · [`Cec4_ManSetParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4280) · [`Gia_ManBoundaryMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4281) · [`Cec_ManCecSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4291) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4349)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
