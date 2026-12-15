# `write_ntk`

[English](../../en/commands/write_ntk.md)

以 ABC 的文本格式导出节点及扇入关系，便于追踪内部编号。

![网络节点 → 按编号列出扇入 → ABC 网络文本](../figures/write_ntk.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
write_ntk nodes.txt
```

生成文件 · `nodes.txt`

## 工作原理

沿每个节点的直接扇入可以重建依赖关系。跨文件比较时先对齐编号。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_ntk <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N` | 源码 · 选项串包含此字母，未见对应操作分支，避免使用 | — |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L166) · [`IoCommandWriteNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3593)

处理函数中出现的符号 · [`Abc_NtkObjNumMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3619) · [`Abc_ObjForEachFanin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3634) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3639)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
