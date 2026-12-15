# `@stitch`

[English](../../en/commands/sn-stitch.md)

在组合证明图上重接 LOOP 边界，保留状态和宏单元切口。若重接导致可观察的组合环则拒绝。

![证明图 → 重接 LOOP 切口 → 拒绝可观察的环](../figures/sn-stitch.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md) → [`@blast`](sn-blast.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@blast -c -f
@stitch
```

## 工作原理

命令使用 `@blast -c -f` 得到的图，报告接合的 LOOP 位数和剩余的组合接口规模。若接下来要回填，请重新运行 `@blast` 建立可用的边界。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@stitch
```

没有单独列出的短选项。

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1138) · [`Sn_CommandStitch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3872)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
