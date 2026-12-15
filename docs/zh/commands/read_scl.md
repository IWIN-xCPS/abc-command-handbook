# `read_scl`

[English](../../en/commands/read_scl.md)

读取事先提取的 SCL 库并恢复映射用的门模型，便于复用已经解析过的 Liberty 数据。

![提取出的 SCL 文件 → 恢复单元数据 → 可复用的映射模型](../figures/read_scl.svg)

## 何时用

同一套库要反复使用时，直接加载已经转换好的数据。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_scl cells.scl
print_lib
```

## 工作原理

读入成功后，命令重新安装 GENLIB 并传递单元编号。用 `-d` 可额外导出 `_temp.lib` 文本，便于检查二进制文件里保存的内容。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_scl [-dh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 切换将解析后的库写入 *_temp.lib | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L109) · [`Scl_CommandReadScl`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L575)

处理函数中出现的符号 · [`Abc_SclReadFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L609) · [`Abc_SclLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L615) · [`Abc_SclWriteLiberty`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L617) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L617) · [`Abc_SclInstallGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L621)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
