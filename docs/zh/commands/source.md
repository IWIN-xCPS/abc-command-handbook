# `source`

[English](../../en/commands/source.md)

从文本文件逐行执行 ABC 命令。调试长流程时用 -x 查看实际执行到哪一行。

![打开 abc.rc → 执行其中的别名定义 → 在当前会话查询 rw · 文件中的每行都由当前解释器执行，执行完毕后 rw 仍会展开为 rewrite。](../figures/source.svg)

## 何时用

经常重复同一段流程时，把命令逐行存进脚本，再用 `source` 读入。

别名与简写 · `so = source -x`

## 快速上手

```abc
source abc.rc
alias rw
```

输出示例

```text
rw              rewrite
```

## 工作原理

读取器把每条命令交回当前解释器，脚本中定义的别名随后也能在交互提示符使用。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
source [-psxh] <file_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 源码 · 启用交互读取。重复指定仍然启用 | — |
| `-p` | 每读一行前显示提示符 | 否 |
| `-s` | 静默忽略不存在的文件 | 否 |
| `-x` | 逐行回显正在执行的命令 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L105) · [`CmdCommandSource`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L704)

处理函数中出现的符号 · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L781) · [`Cmd_HistoryAddCommand`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L837) · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L846)

[`help`](help.md) · [`alias`](alias.md) · [术语表](../glossary.md)
