# `write_json`

[English](../../en/commands/write_json.md)

写出会话保存的 JSON 对象。先用 read_json 装入数据，普通网表需要对应的网表写出器。

![会话中的 JSON 对象 → 序列化已存数据 → JSON 文档](../figures/write_json.svg)

## 何时用

示例准备步骤 · [`read_json`](read_json.md)

## 快速上手

```abc
read_json examples/lab/tree.json
write_json copy.json
```

生成文件 · `copy.json`

## 工作原理

本例把先前解析的树写为 `copy.json`。检查对象字段与数组次序是否保留。

结构化交换依靠字段名、对象编号和嵌套关系恢复数据。语法正确的文件仍需要符合读取端的数据布局。

## 参数

```text
write_json [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 输出提取后的版本 | — |
| `-h` | 显示帮助信息 | — |

## 易错点

核对写入端版本和字段类型，尤其注意编号与名称的对应关系。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L179) · [`IoCommandWriteJson`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4439)

处理函数中出现的符号 · [`Json_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4441) · [`Json_Extract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4442)

[`read`](read.md) · [`print_io`](print_io.md) · [`read_json`](read_json.md) · [术语表](../glossary.md)
