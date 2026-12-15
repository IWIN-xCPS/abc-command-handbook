# `&lnetread`

[English](../../en/commands/gia-lnetread.md)

双文件模式提取仿真输入并写到第二个文件。

![原始样本文件 → 提取仿真输入 → 写入第二个向量文件](../figures/gia-lnetread.svg)

## 何时用

单文件路径则尝试构建 GIA。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&lnetread samples.txt inputs.bin
```

## 工作原理

双文件模式要求首个文件每行是等宽的 0/1 文本，以 LF 换行。最右位对应输入 0，程序按输入打包，每 64 个样本一字，末尾补零。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&lnetread [-vh] <file> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L101) · [`Abc_CommandAbc9LNetRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1959)

处理函数中出现的符号 · [`Gia_ManReadSimInfoInputs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1962)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
