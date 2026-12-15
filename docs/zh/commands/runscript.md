# `runscript`

[English](../../en/commands/runscript.md)

迭代执行脚本。脚本中的星号可替换为按起始值与步长生成的数字，便于扫描参数。

![起始值与步长 → 替换脚本中的星号 → 逐个参数运行脚本](../figures/runscript.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
runscript -I 3 -S print_stats
```

## 工作原理

不含星号时，每轮原样执行同一条命令。如果脚本会修改网络，后一轮就从前一轮的结果出发，除非脚本本身重新读入设计。

脚本依次解释各条命令。前一步修改的网络、库或配置会成为后续步骤的输入。

## 参数

```text
runscript [-IBA num] [-S str] [-rvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I <num>` | 迭代次数 | 10 |
| `-B <num>` | 起始编号 | 1 |
| `-A <num>` | 每轮迭代的增量 | 1 |
| `-S <str>` | 要重复执行的脚本 | 无 |
| `-r` | 切换倒序计数 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L71) · [`Abc_CommandRunScript`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L283)

处理函数中出现的符号 · [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L352)

[`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [`read`](read.md) · [术语表](../glossary.md)
