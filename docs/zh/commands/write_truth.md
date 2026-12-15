# `write_truth`

[English](../../en/commands/write_truth.md)

把输出函数的真值表写到文件。输入数每增加一位，完整表的行数翻倍。

![两个独立输入 → 四个输出值 → 按赋值编号打包 · 示例中与函数按编号递增依次得到 0、0、0、1。第 0 位写在最右端时，真值字为 1000。](../figures/write_truth.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md)

## 快速上手

```abc
read_truth 8
write_truth table.txt
```

生成文件 · `table.txt`

## 工作原理

n 个独立输入需要每个输出保存 2 的 n 次方个位。先在小锥上确认位序。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
write_truth [-xrh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-x` | 切换二进制和十六进制表示 | hex |
| `-r` | 切换真值表的位序 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L174) · [`IoCommandWriteTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4084)

处理函数中出现的符号 · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4133) · [`Abc_NtkPo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4133) · [`Abc_ObjFaninNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4134) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4149) · [`Hop_ManConvertAigToTruth`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4151)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
