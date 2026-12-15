# `&mulbox`

[English](../../en/commands/gia-mulbox.md)

从未映射的与反图提取乘法器和寄存器白盒，同时把单元延迟模型写入指定的盒库文件。

![未映射的与反图 → 封装乘法器和寄存器 → 写出单位延迟盒库](../figures/gia-mulbox.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read multiplier.aig
&mulbox multiplier.box
```

## 工作原理

白盒保留模块边界，同时让工具看见内部功能。用 `-v` 核对提取出的乘积位宽和数量，尤其要留意截断乘积的设计。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&mulbox [-vh] <boxlib>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换打印乘积位宽与数量 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L152) · [`Abc_CommandAbc9MulBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3321)

处理函数中出现的符号 · [`Gia_ManMulBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L3335)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
