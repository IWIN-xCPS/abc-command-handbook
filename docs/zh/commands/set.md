# `set`

[English](../../en/commands/set.md)

给会话参数赋值。

## 何时用

参数是否改变算法取决于该算法是否读取这个名称。

别名与简写 · `sa = set autoexec ps`

## 快速上手

```abc
set handbook_demo on
set
```

输出示例

```text
capounix        MetaPl-Capo10.1
capowin         MetaPl-Capo10.1-Win32.exe
check
…
sisunix         sis
siswin          sis.exe
```

## 工作原理

不带参数时列出当前绑定，可在改动前后各执行一次，检查拼写和值。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
set [-h] <name> <value>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L106) · [`CmdCommandSetVariable`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L887)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
