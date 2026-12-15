# `echo`

[English](../../en/commands/echo.md)

写出脚本进度标记。

## 何时用

把电路名放在统计输出前，批量日志就能按设计分段。

## 快速上手

```abc
echo begin
```

输出示例

```text
begin
```

## 工作原理

本例只打印 `begin`。配对使用开始和结束标记，可以定位在哪条命令之后中断。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
echo [-h] string
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |
| `-n` | 省略末尾换行 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L97) · [`CmdCommandEcho`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L313)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
