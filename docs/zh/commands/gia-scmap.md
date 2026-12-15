# `&scmap`

[English](../../en/commands/gia-scmap.md)

选择共享覆盖的标准单元映射，同时考虑缓冲和尺寸调整对结果的影响。

![候选单元覆盖 → 考虑缓冲与尺寸调整 → 选择共享覆盖](../figures/gia-scmap.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
&get
&scmap
&ps
```

## 工作原理

多个输出锥可共用同一单元。共享能减少重复面积，但增加的负载也会影响缓冲需求。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
&scmap [-T <num>] [-qrtsvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | -t 模式的延迟下界，单位为皮秒，0 表示已找到的最佳延迟 | 0 |
| `-q` | 切换在插入缓冲后测量窗口的高质量映射 | 否 |
| `-r` | 切换在结构调整循环中执行高质量映射 | 否 |
| `-t` | 切换在 -r 后按延迟约束恢复面积 | 否 |
| `-s` | 切换为尚无结构选择的 AIG 创建综合候选 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L94) · [`Abc_CommandAbc9Scmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2487)

处理函数中出现的符号 · [`Gia_ManScmapChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2528) · [`Gia_ManScmapTarget`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2530) · [`Gia_ManScmapQuality`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2531) · [`Gia_ManScmap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2532)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
