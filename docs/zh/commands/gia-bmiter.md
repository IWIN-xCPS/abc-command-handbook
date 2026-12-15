# `&bmiter`

[English](../../en/commands/gia-bmiter.md)

为当前规格和实现构造边界比较电路。使用前核对两侧边界端口的对应关系。

![规格与实现 → 配对边界信号 → 边界比较电路](../figures/gia-bmiter.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read spec.aig
&bmiter -I 2 impl.aig
```

## 工作原理

本版解析 `-I` 后未将读到的数值传给 `Gia_ManBoundaryMiter`。生成的图会替换当前 GIA，仍须单独求解。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
&bmiter -I <biNum> [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <biNum>` | 边界输入数 | — |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L133) · [`Abc_CommandAbc9BMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4191)

处理函数中出现的符号 · [`Gia_ManBoundaryMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4193) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4238) · [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L4245)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
