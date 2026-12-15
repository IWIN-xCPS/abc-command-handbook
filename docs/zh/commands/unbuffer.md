# `unbuffer`

[English](../../en/commands/unbuffer.md)

折叠已映射网络中的缓冲树。选用反相器移除模式时还需要保留输入极性信息。

![带缓冲的网络 → 折叠缓冲树 → 驱动门直接连接负载](../figures/unbuffer.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
unbuffer
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## 工作原理

串联两个反相器会恢复原极性，串联三个则仍需一次反相。折叠树时要分别检查每条分支的反相次数是奇数还是偶数。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
unbuffer [-ivh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-i` | 切换移除反相器 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L116) · [`Scl_CommandUnBuffer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1096)

处理函数中出现的符号 · [`Abc_SclUnBufferPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1129) · [`Abc_SclUnBufferPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1131)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
