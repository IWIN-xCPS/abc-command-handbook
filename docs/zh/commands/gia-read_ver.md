# `&read_ver`

[English](../../en/commands/gia-read_ver.md)

先读入层次 Verilog 网表，再展开模块边界得到 GIA。用于已结构化的设计。

![结构化 Verilog → 展开模块实例 → 构建 GIA 逻辑](../figures/gia-read_ver.svg)

## 何时用

网表包含多层模块，想在 GIA 中查看展开后的逻辑时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read_ver hierarchical.v
&ps
```

## 工作原理

程序先按文件类型读取网表，展开后释放临时网表。查看结果用 `&ps`，普通工作区的 `print_stats` 可能仍显示先前的设计。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&read_ver [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换额外的详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L96) · [`Abc_CommandAbc9ReadVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L825)

处理函数中出现的符号 · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L863) · [`Io_ReadNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L870) · [`Abc_NtkFlattenHierarchyGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L876)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
