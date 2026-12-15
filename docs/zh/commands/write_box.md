# `write_box`

[English](../../en/commands/write_box.md)

把当前盒库写入单独文件，方便在另一会话恢复模块的边界模型。

![当前盒库 → 写出延迟表 → 普通格式的盒库文件](../figures/write_box.svg)

## 何时用

示例准备步骤 · [`read_box`](read_box.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_box blocks.box
write_box copy.box
```

## 工作原理

写出程序使用与 `print_box` 相同的普通格式。若原库用 `-e` 读入，`seq` 和 `outer` 等扩展标记不会出现在这份导出里，请保留原文件。

沿逻辑路径累计延时可以估算到达时间。要求时间与到达时间之差为裕量，负值提示约束未满足。

## 参数

```text
write_box [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

先核对时间单位、负载和约束。层数只反映结构，无法代替带库的延时分析。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L69) · [`If_CommandWriteBox`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L543)

处理函数中出现的符号 · [`If_LibBoxWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L574)

[`map`](map.md) · [`print_level`](print_level.md) · [`print_stats`](print_stats.md) · [`read_box`](read_box.md) · [术语表](../glossary.md)
