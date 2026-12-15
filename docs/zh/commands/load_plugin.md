# `load_plugin`

[English](../../en/commands/load_plugin.md)

查询可信外部插件提供的命令，将它们注册到指定分组。

![外部插件 → 查询命令名称 → 注册到指定分组](../figures/load_plugin.svg)

## 何时用

加载过程会执行插件程序。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
load_plugin tools/plugin Demo
```

## 工作原理

插件须响应 `-abc -list-commands` 查询。只有能返回命令列表的可执行文件才适合这一接口。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
load_plugin [-pvh] <plugin_dir\binary_name> <section_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 启用详细输出 | 否 |
| `-p` | 切换是否在 PATH 中查找命令 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L130) · [`Cmd_CommandAbcLoadPlugIn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L634)

处理函数中出现的符号 · [`Util_SignalTmpFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L685) · [`Util_SignalSystem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L710) · [`Cmd_CommandAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L734) · [`Util_SignalTmpFileRemove`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdPlugin.c#L751)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
