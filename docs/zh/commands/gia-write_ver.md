# `&write_ver`

[English](../../en/commands/gia-write_ver.md)

将当前 GIA 导出为 Verilog，或用 `-l` 导出已有 LUT 映射。若要按原始层次恢复模块，`-S` 需要普通工作区的对应网络。

![当前图或 LUT 覆盖 → 用 -l 选择已映射逻辑 → Verilog 网表](../figures/gia-write_ver.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&write_ver -l result.v
```

生成文件 · `result.v`

## 工作原理

示例用 `&if -K 4` 做映射，再将 LUT 连接写入 `result.v`。没有映射时不能用 `-l`。传入 `-S original.v` 会改走另一条路径，将普通网络 `pNtkCur` 的逻辑插回原层次网表。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&write_ver [-S <file>] [-cglvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S file` | 读取原始层次网表，并将普通工作区的对应网络插回层次结构 | — |
| `-c` | 为时序 AIG 增加时钟与复位端口 | 是 |
| `-g` | 切换输出门实例或 assign 语句 | assigns |
| `-l` | 为已映射的 AIG 写出基于六输入 LUT 的 Verilog | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L97) · [`Abc_CommandAbc9WriteVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1642)

处理函数中出现的符号 · [`Gia_WriteVerilogInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1644) · [`Gia_WriteMappedVerilog`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1645) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1705) · [`Io_ReadNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1725) · [`Abc_NtkInsertHierarchyGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1731)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&if`](gia-if.md) · [术语表](../glossary.md)
