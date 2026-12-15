# `cexmerge`

[English](../../en/commands/cexmerge.md)

用一条较短的当前反例替换已存反例中的一段，合并后的轨迹写回保存槽。

![原路径从 s 到 u → 选取第 F 至 G 帧 → 用更短的路径代替 · 在原始电路上重放验证替换结果。缩短后的失败轨迹仍要能复现错误。](../figures/cexmerge.svg)

## 何时用

已经保存一条长反例，又找到能替换其中一段的短轨迹时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
cexmerge -F 1 -G 4
```

## 工作原理

起止帧从 0 编号。合并前先确认新轨迹能够缩短指定区间，否则入口会拒绝替换。

反例记录初始状态与逐帧输入。按原转移关系重放后，指定输出应在报告帧触发。

## 参数

```text
cexmerge [-FG num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 从 0 开始编号的起始帧 | 0 |
| `-G num` | 从 0 开始编号的结束帧 | 1000000000 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

输入或寄存器重排后先恢复对应关系。反例格式、位序和帧号都影响重放。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L101) · [`Abc_CommandCexMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1052)

处理函数中出现的符号 · [`Abc_CexMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L1112)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [术语表](../glossary.md)
