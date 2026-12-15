# `&reduce`

[English](../../en/commands/gia-reduce.md)

利用图上已有的等价类合并冗余节点。只有已经可靠建立的关系才适合用于规约。

![可信的等价类 → 选择代表节点 → 合并冗余节点](../figures/gia-reduce.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read classified.aig
&reduce
&ps
```

## 工作原理

默认路径在合并后重新映射等价类。`-a` 改为使用全部关系并追加时序结构清理，因此候选关系尚未验证时要格外谨慎。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&reduce [-advh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换合并全部等价关系 | 否 |
| `-d` | 切换双输出合并 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L135) · [`Abc_CommandAbc9Reduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3553)

处理函数中出现的符号 · [`Gia_ManEquivReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3586) · [`Gia_ManSeqStructSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3587) · [`Gia_ManEquivReduceAndRemap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3591)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
