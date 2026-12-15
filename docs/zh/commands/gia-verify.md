# `&verify`

[English](../../en/commands/gia-verify.md)

对照文件检查当前组合设计，处理含盒子结构的图时先核对接口与时序信息。

![当前 GIA 与参考设计 → 对齐接口与盒子 → 检查组合行为](../figures/gia-verify.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&verify reference.aig
```

## 工作原理

盒子接口及其假设决定验证边界。先确保参考文件和当前图对这些模块的处理一致。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&verify [-CT num] [-sydvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-T num` | 近似运行时限（秒） | 0 |
| `-s` | 切换使用时序验证 | 否 |
| `-y` | 切换生成对象编号对应关系，仅适用于组合等价检查 | 否 |
| `-d` | 切换导出准备比较的 AIG | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L122) · [`Abc_CommandAbc9Verify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3257)

处理函数中出现的符号 · [`Extra_FileNameCorrectPath`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3311) · [`Gia_ManVerifyWithBoxes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L3314)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
