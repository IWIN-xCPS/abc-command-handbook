# `write_book`

[English](../../en/commands/write_book.md)

将网络导出为一组 Bookshelf 布局文件。即使只有一个与门，导出也可能中途退出。

![待布局网络 → 尝试导出 Bookshelf → 单个与门也可能触发中止](../figures/write_book.svg)

## 何时用

阅读布局脚本时，用它识别 Bookshelf 文件的共同前缀。需要可靠导出时，请先保存设计，并在独立目录中检查输出。

## 快速上手

**仅供识别脚本。** `write_book floor` 会尝试写出以 `floor` 开头的布局文件。对同一份单门设计重复导出时，既出现过成功，也出现过断言失败。

## 工作原理

前缀 `floor` 对应 `.aux`、`.nodes`、`.nets`、`.pl`、`.scl` 和 `.wts` 六个文件。`.aux` 列出配套文件。写入布局时，`Io_NtkOrderingPads` 会检查已排列的端口数量。数量不符时会触发断言。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

失败时也可能留下六个文件。先看进程是否正常结束，再核对 `.pl` 中的端口与 `.nodes` 的声明。成功的单门示例中 `.wts` 也可能为空。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L158) · [`IoCommandWriteBook`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2726) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioWriteBook.c#L723-L765)

处理函数中出现的符号 · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2746)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
