# `&sw_`

[English](../../en/commands/gia-sw_.md)

先 `&put`，再清扫并重新结构哈希，最后取回图。若普通工作区仍是 AIG，经典 `sweep` 会拒绝执行。

![&put 转回逻辑网络 → sweep 清理冗余 → strash 后执行 &get](../figures/gia-sw_.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias &sw_` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&sw_
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      23  lev =    7 (   5.33)  mem = 0.00 MB
```

## 工作原理

示例先执行 `&if -K 4`，使 `&put` 能把映射结果送入普通工作区作为逻辑网络。最后的 `st` 重建 AIG，再由 `&get` 写回 GIA 工作区。

```text
&put
sweep
st
&get
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L125)

[`&put`](gia-put.md) · [`sweep`](sweep.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`&if`](gia-if.md) · [术语表](../glossary.md)
