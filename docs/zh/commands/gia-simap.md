# `&simap`

[English](../../en/commands/gia-simap.md)

安装简化单元库后，用外部求解器 `kadical` 搜索规模受限的 AIG 映射。运行前需准备相容的求解器程序。

![简化单元库 → 限定映射规模 → 调用外部 kadical 搜索](../figures/gia-simap.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&simap -B 20
```

## 工作原理

`-B` 限制解的规模。Windows 版本调用 `kadical.exe`。若出现 `Simple mapping has failed`，先检查外部求解器能否启动，再判断规模限制是否合理。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
&simap [-BRCT num] [-fvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B num` | 解的规模上限 | 0 |
| `-R num` | 随机数生成器种子 | 0 |
| `-C num` | 冲突次数上限 | 0 |
| `-T num` | 运行时限（秒） | 0 |
| `-f` | 切换是否保留中间 CNF 文件 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L95) · [`Abc_CommandAbc9Simap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2384)

处理函数中出现的符号 · [`Mio_IntallSimpleLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2386) · [`Gia_ManSimpleMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2387)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
