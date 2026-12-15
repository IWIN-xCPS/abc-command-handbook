# `unset`

[English](../../en/commands/unset.md)

移除会话参数的绑定。若脚本依赖该设置，应在下次运行前重新赋值。

## 何时用

示例准备步骤 · [`set`](set.md)

## 快速上手

```abc
set handbook_demo on
unset handbook_demo
```

## 工作原理

删除后用无参 `set` 检查目标名称是否已消失，再观察下游命令采用的缺省行为。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
unset [-h] <name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L107) · [`CmdCommandUnsetVariable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L992)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [`set`](set.md) · [术语表](../glossary.md)
