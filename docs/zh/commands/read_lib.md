# `read_lib`

[English](../../en/commands/read_lib.md)

加载标准单元库，让 ABC 知道有哪些逻辑门可用、每个门占多大面积、信号通过它需要多久。

![Liberty 文本 → 解析单元和时序 → 面积与延迟模型](../figures/read_lib.svg)

## 何时用

想估算标准单元映射后的面积或时延，先导入目标工艺的 Liberty 库。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
print_lib
```

## 工作原理

本版至少需要三个单元类别才会安装新库。多个驱动规格可归在同一类别，因此只有三种尺寸的反相器仍不足以通过检查。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_lib [-SG float] [-M num] [-dnuvwmpash] [-X cell_name] <file> [file2]
```

只加载一个库时，给出一个文件名即可。第二个文件是可选的。

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S float` | 生成库使用的输入转换时间参数 | 0.00 |
| `-G float` | 生成库使用的增益参数 | 0.00 |
| `-M num` | 跳过成员数小于此值的门类别 | 0 |
| `-X name` | 将单元名加入 ABC 禁用列表，可重复指定 | — |
| `-d` | 切换将解析后的库写入 *_temp.lib | 否 |
| `-n` | 切换用短字符串替换门名和引脚名 | 否 |
| `-u` | 切换将所有单元面积设为 1 | 否 |
| `-v` | 切换写出详细信息 | 是 |
| `-w` | 切换写出被跳过的门信息 | 否 |
| `-m` | 切换与已有库合并 | 否 |
| `-p` | 切换为单元名添加前缀 | 否 |
| `-a` | 切换按增益建模时读取所有单元 | 否 |
| `-s` | 切换跳过双输出单元 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L105) · [`Scl_CommandReadLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L177)

处理函数中出现的符号 · [`Scl_ReadLibraryFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L279) · [`Abc_SclLibFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L283) · [`Abc_SclMergeLibraries`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L287) · [`Abc_SclLibClassNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L309) · [`Abc_SclLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L315)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
