# `print_tim`

[English](../../en/commands/print_tim.md)

检查 GIA 所附的时序管理器。详细模式还会列出盒实例的复制信息。

![GIA → 查看附带的时序管理器 → -v 显示盒副本信息](../figures/print_tim.svg)

## 何时用

示例准备步骤 · [`&read`](gia-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&read boxed.aig
print_tim -v
```

## 工作原理

即使普通网络已加载 Liberty，当前 GIA 也可能没有时序管理器。遇到 `does not have a timing manager` 时，先核对读入的图是否携带盒边界时序数据。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
print_tim [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L70) · [`If_CommandPrintTim`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L598)

处理函数中出现的符号 · [`Tim_ManPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L627) · [`Tim_ManPrintBoxCopy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L629)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`&read`](gia-read.md) · [术语表](../glossary.md)
