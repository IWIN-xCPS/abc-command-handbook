# `sleep`

[English](../../en/commands/sleep.md)

暂停执行指定秒数。

## 何时用

传入文件名时还会等待文件出现，文件始终缺失会阻塞流程。

## 快速上手

```abc
sleep -N 0
```

## 工作原理

用文件存在性同步时，旧文件可能提前满足条件。为每次运行使用独立文件名。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
sleep [-N <num>] [-h] <file_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 持续时间，单位为秒 | 1 |
| `-h` | 显示用法并返回。 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L96) · [`CmdCommandSleep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L254)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
