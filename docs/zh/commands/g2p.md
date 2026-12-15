# `g2p`

[English](../../en/commands/g2p.md)

从已有门级抽象导出网络，写入固定文件 `2.aig` 后运行 PDR。先确认抽象信息存在且文件可覆盖。

![已有门级抽象 → 导出抽象并写入 2.aig → 在抽象电路上运行 PDR](../figures/g2p.svg)

## 何时用

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias g2p` 查看它依次执行哪些命令。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
g2p
```

## 工作原理

`&gla_derive` 产生的是抽象电路。在抽象模型上找到的反例可能来自被放宽的逻辑约束，需回到原电路核实。

```text
&ps
&gla_derive
&put
w 2.aig
pdr -v
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L124)

[`&ps`](gia-ps.md) · [`&gla_derive`](gia-gla_derive.md) · [`&put`](gia-put.md) · [`write`](write.md) · [`pdr`](pdr.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [术语表](../glossary.md)
