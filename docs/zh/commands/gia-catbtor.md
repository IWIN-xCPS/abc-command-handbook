# `&catbtor`

[English](../../en/commands/gia-catbtor.md)

解析并打印 BTOR 文件，便于在导入流程前检查表达式和节点引用。

![BTOR 文本 → 解析节点引用 → 查看表达式](../figures/gia-catbtor.svg)

## 何时用

怀疑 BTOR 文件的节点引用有误时，先检查解析后的列表。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&catbtor controller.btor
```

## 工作原理

处理函数直接返回解析器的状态。打印出的节点列表便于检查文件，当前 GIA 不会因此被替换。

相对文件名以 ABC 进程的工作目录为起点。脚本中同名路径可能指向不同设计。

## 参数

```text
&catbtor [-v] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | — |

## 易错点

先在空目录中试运行，备份目标文件，检查命令会枚举或改写哪些路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L103) · [`Abc_CommandAbc9CatBtor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L2065)

处理函数中出现的符号 · [`Abc_BtorCat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L2066)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
