# `super`

[English](../../en/commands/super.md)

从指定 GENLIB 枚举有界的门树并预计算超级门库。

![GENLIB 单元 → 枚举有界门树 → 超级门库](../figures/super.svg)

## 何时用

控制输入数、逻辑层数和候选总量以限制搜索。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
super -I 3 -L 2 -N 100 cells.genlib
```

## 工作原理

例如两个二输入与门串接可形成三输入、两层的门树。`-I 3 -L 2` 允许这种候选，`-N` 则限制整个枚举过程考察的候选数。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
super [-ILNT num] [-DA float] [-E file] [-sovh] <genlib_file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 超级门的最大输入数 | 5 |
| `-L num` | 组成门树的最大层数 | 2 |
| `-N num` | 参与评估的超级门数量上限 | 0 |
| `-T num` | 近似运行时间上限，以秒计 | 0 |
| `-D float` | 超级门的最大延迟 | 0.00 |
| `-A float` | 超级门的最大面积 | 0.00 |
| `-E file` | 含待排除 GENLIB 门名的文件 | — |
| `-s` | 切换在输入端使用反相器 | 否 |
| `-o` | 切换按旧格式导出超级门库 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L50) · [`Super_CommandSupergates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L150)

处理函数中出现的符号 · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L258) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L262) · [`Mio_LibraryRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L270) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L278) · [`Mio_LibraryReadName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/super/super.c#L278)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
