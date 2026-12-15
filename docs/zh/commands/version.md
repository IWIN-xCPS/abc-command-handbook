# `version`

[English](../../en/commands/version.md)

打印当前 ABC 的版本字符串。

## 何时用

记录实验时还应保存源码提交和构建配置。

## 快速上手

```abc
version
```

输出示例

```text
UC Berkeley, ABC 1.01 (compiled Dec 15 2026 15:12:58)
```

## 工作原理

本例显示 `ABC 1.01` 和编译时间。多个源码提交可以共享该版本号。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
version [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L119) · [`CmdCommandVersion`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3072)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
