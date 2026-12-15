# `wrap`

[English](../../en/commands/wrap.md)

把文本的各行包装成 C 语言打印语句写入另一文件。

![文本行 → 逐行转义并加引号 → 含 C 打印语句的文件](../figures/wrap.svg)

## 何时用

嵌入代码前需自行核对引号和格式字符。

## 快速上手

```abc
wrap examples/flows/and.blif wrapped.txt
```

生成文件 · `wrapped.txt`

## 工作原理

示例输入首行为 `.model gate`，输出第一条打印语句会在这一行后补换行符。检查生成的 `wrapped.txt` 即可看到转换结果。

相对文件名以 ABC 进程的工作目录为起点。脚本中同名路径可能指向不同设计。

## 参数

```text
wrap [-h] <file> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示用法 | — |

## 易错点

先在空目录中试运行，备份目标文件，检查命令会枚举或改写哪些路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L145) · [`Abc_CommandWrap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2882)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
