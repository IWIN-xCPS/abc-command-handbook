# `read_box`

[English](../../en/commands/read_box.md)

读取模块盒库供带盒边界的时序与映射流程使用。扩展格式需选用相应读取模式。

![盒描述文件 → 解析引脚和时序弧 → 内存中的盒库](../figures/read_box.svg)

## 何时用

电路有需要保留边界的模块时，为映射和时序分析提供这些模块的描述。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_box blocks.box
print_box
```

## 工作原理

普通记录以名称、编号、类型、输入数和输出数开头。若首项为 `.box`，改用 `-e` 读取，并检查延迟表恰好包含输入数乘输出数个条目。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
read_box [-evh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-e` | 切换读取扩展格式 | 否 |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L67) · [`If_CommandReadBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L404)

处理函数中出现的符号 · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L449) · [`If_LibBoxRead2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L457) · [`If_LibBoxRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L457) · [`If_LibBoxFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L464)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
