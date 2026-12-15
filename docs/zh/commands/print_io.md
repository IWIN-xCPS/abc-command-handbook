# `print_io`

[English](../../en/commands/print_io.md)

查看当前网络的端口名称和顺序，或指定一个节点查看直接连接的上下游。

![输入 a 和 b → 节点 ab → 下游 abc、x、y · 在 pilot.blif 中，print_io ab 虽显示 Fanouts (2)，却列出了三个下游节点。本例以名称列表为准。](../figures/print_io.svg)

## 何时用

在 [`cec`](cec.md) 报告端口无法匹配时，先核对两边的输入、输出名。若想沿着一条信号线手工追踪，给出节点名。

加载 `abc.rc` 后，`pio` 是 `print_io` 的短名。

## 快速上手

```abc
read examples/pilot.blif
print_io
```

输入从 `0=a` 排到 `9=sel`，输出依次是 `match`、`mux`、`parity`。`Latches (0)` 表示这个例子没有锁存器。

```abc
read examples/pilot.blif
print_io ab
```

`ab` 由 `a` 和 `b` 驱动，直接送往 `abc`、`x`、`y` 三处。注意本版本实际打印 `Fanouts (2)`，括号内的数字有误。

## 工作原理

不传节点时，ABC 按当前网络中的顺序分别列出主输入和主输出，两组编号都从零开始。锁存器按名称和两端信号列出。指定节点时，打印函数遍历直接扇入和直接扇出。若传入打印函数的是主输出对象，它会先取该输出的驱动节点。

## 参数

`print_io [-fh] [node]`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-f` | 开 | 切换整网清单中的锁存器部分，指定一次可隐藏。 |
| `-h` | — | 显示帮助。 |

## 易错点

- `Fanouts` 后的数字误用了扇入数。名称列表确实遍历扇出，以上例的三个名字为准。
- [`strash`](strash.md) 后内部名称可能已经消失。按原名查询应在结构变换前进行。
- 查看 GIA 转回的接口前先执行 [`&put`](gia-put.md)。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L95) · [`Abc_CommandPrintIo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L363-L419)
- [`Abc_NtkPrintIo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L522-L546) 按顺序枚举端口和锁存器。
- [`Abc_NodePrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L1071-L1090) 对照第 1086 行的计数与下一行的遍历。
