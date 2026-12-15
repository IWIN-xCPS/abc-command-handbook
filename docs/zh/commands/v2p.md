# `v2p`

[English](../../en/commands/v2p.md)

把已有的可变时帧抽象转成门级抽象，导出 `1.aig` 后运行 PDR。执行前确认抽象状态和输出文件名。

![时帧抽象 → 转成门级抽象并写入 1.aig → 对导出网络运行 PDR](../figures/v2p.svg)

## 何时用

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias v2p` 查看它依次执行哪些命令。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
v2p
```

## 工作原理

`&vta_gla` 把不同时间帧中的抽象信息汇总到门级，然后由 `&gla_derive` 构造电路。若已有门级抽象，可以从 `g2p` 开始。

```text
&vta_gla
&ps
&gla_derive
&put
w 1.aig
pdr -v
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L123)

[`&vta_gla`](gia-vta_gla.md) · [`&ps`](gia-ps.md) · [`&gla_derive`](gia-gla_derive.md) · [`&put`](gia-put.md) · [`write`](write.md) · [`pdr`](pdr.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [术语表](../glossary.md)
