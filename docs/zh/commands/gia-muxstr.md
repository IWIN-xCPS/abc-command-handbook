# `&muxstr`

[English](../../en/commands/gia-muxstr.md)

找出多个输出共享的输入，按余因子分组。在分组能简化控制编码时重建选择逻辑。没有可简化的分组时，入口可能报告变换失败。

![共享控制输入 → 按余因子分组 → 更简单时重编码](../figures/gia-muxstr.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read shared_selects.aig
&muxstr
```

## 工作原理

若控制位的四种组合只选中两种不同的数据函数，就可能用一位重新编码选择。各组合都选中不同函数时，这种压缩没有空间。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&muxstr [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L150) · [`Abc_CommandAbc9MuxStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3280)

处理函数中出现的符号 · [`Gia_ManCofStructure`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3282)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
