# `read_json`

[English](../../en/commands/read_json.md)

解析 JSON 对象和字符串表并存入会话，后续由 write_json 使用。它不会把对象自动转成当前逻辑网络。

![JSON 文档 → 解析对象与字符串 → 会话对象存储区](../figures/read_json.svg)

## 何时用

其他工具导出了可识别的 JSON 数据时，用它把数据带入 ABC。

## 快速上手

```abc
read_json examples/lab/tree.json
write_json tree.json
```

生成文件 · `tree.json`

## 工作原理

本例把已读入的数据重新写成 `tree.json`。比较解析后的字段，空白格式可能变化。

结构化交换依靠字段名、对象编号和嵌套关系恢复数据。语法正确的文件仍需要符合读取端的数据布局。

## 参数

```text
read_json [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

核对写入端版本和字段类型，尤其注意编号与名称的对应关系。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L142) · [`IoCommandReadJson`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1830)

处理函数中出现的符号 · [`Json_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1832)

[`read`](read.md) · [`print_io`](print_io.md) · [术语表](../glossary.md)
