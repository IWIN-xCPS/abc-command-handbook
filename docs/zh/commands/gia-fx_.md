# `&fx_`

[English](../../en/commands/gia-fx_.md)

通过普通工作区执行清扫、积之和转换和公因子提取，再把结构哈希结果取回。注意清扫步骤要求逻辑网络。

![&put 传出已映射的图 → 清扫并提取与或式子项 → 哈希后用 &get 取回](../figures/gia-fx_.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

在手册根目录启动 ABC。先输入 `source abc.rc` 加载脚本，再用 `alias &fx_` 查看它依次执行哪些命令。

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&fx_
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    5 (   4.33)  mem = 0.00 MB
```

## 工作原理

示例先执行 `&if -K 4`，让 `sweep` 接收到逻辑网络。若只需在已有映射上提取因子，也可以直接用 `&fx`。

```text
&put
sweep
sop
fx
st
&get
```

## 参数

这是 `abc.rc` 中的命令序列。要改参数，展开后修改对应步骤，再逐条执行。

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[脚本定义](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L126)

[`&put`](gia-put.md) · [`sweep`](sweep.md) · [`sop`](sop.md) · [`fx`](fx.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [`&if`](gia-if.md) · [术语表](../glossary.md)
