# `&move_names`

[English](../../en/commands/gia-move_names.md)

将普通网络的组合端口名按位置复制到 GIA。命令会检查两侧数量，仍需确认端口顺序没有变化。

![普通网络的端口名 → 按位置匹配端口 → 复制到 GIA 端口](../figures/gia-move_names.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&move_names
&put
print_io
```

输出示例

```text
Primary inputs (10):  0=a 1=b 2=c 3=d 4=e 5=f 6=g 7=h 8=k 9=sel
Primary outputs (3): 0=match 1=mux 2=parity
Latches (0):
```

## 工作原理

示例恢复出 `0=match`、`1=mux`、`2=parity`。若先前交换过后两个输出，同样的名称列表也可能将两个函数标反。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&move_names [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-n` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L84) · [`Abc_CommandAbc9MoveNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1245)

处理函数中出现的符号 · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1270) · [`Gia_ManCoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1275) · [`Abc_NtkCollectCiNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1282) · [`Abc_NtkCollectCoNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1283)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
