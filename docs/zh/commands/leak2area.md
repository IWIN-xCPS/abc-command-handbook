# `leak2area`

[English](../../en/commands/leak2area.md)

在库中把面积代价改为原面积和漏电值的加权和，方便用面积优化器探索漏电权衡。

![原面积和漏电功耗 → 使用 -A 1 和 -B 0.1 → 得到新的面积代价 · 面积字段现在包含漏电惩罚项。若再次执行同一命令，会从新代价 2.5 开始计算。](../figures/leak2area.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
leak2area -A 1 -B 0.1
```

## 工作原理

若面积为 2、漏电值为 5，示例参数会把面积字段改为 2 + 0.1 × 5 = 2.5。再次执行会用更新后的面积计算，换权重前应重载原库。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
leak2area [-AB float] [-v]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A float` | 转换面积时的乘法系数 | 1.00 |
| `-B float` | 转换漏电值时的乘法系数 | 1.00 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L108) · [`Scl_CommandLeak2Area`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L503)

处理函数中出现的符号 · [`Abc_SclConvertLeakageIntoArea`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L549)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [术语表](../glossary.md)
