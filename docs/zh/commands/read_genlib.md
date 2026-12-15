# `read_genlib`

[English](../../en/commands/read_genlib.md)

加载 GENLIB 文件中的门函数、面积和引脚延迟，供标准单元映射使用。

![teaching.genlib → 解析函数与引脚 → 11 个门可供映射 · 载入该库后，对 pilot 电路依次执行 strash 和 map，得到面积 20.00、延迟 4.90。](../figures/read_genlib.svg)

## 何时用

在 [`map`](map.md) 或 [`&nf`](gia-nf.md) 之前选择目标库。读取设计用 [`read`](read.md)，两者可以在同一会话中分别加载。

内置名 `read_library` 与 `read_genlib` 使用同一处理函数。`abc.rc` 把 `rlib` 展开为 `read_library`，把 `rlibc` 展开为 `read_library cadence.genlib`。后者需要自行提供该库。

## 快速上手

```abc
read_genlib -v examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
```

`-v` 确认载入了 11 个门。映射后面积为 20.00，延迟为 4.90。接着测试输入数限制。

```abc
read_genlib -v -K 2 examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
```

`-K 2` 仍载入 11 个门，映射结果相同。这个库每个多输入门只写一条通配的 `PIN *`，在筛选时只计作一条记录。

## 工作原理

### 看懂一个单元

教学库的 `GATE AND3 2 Y=A*B*C;` 定义了名称、面积 2 和输出函数。下一行的 `PIN * NONINV 1 9 1.3 0 1.3 0` 为所有输入指定相同模型，依次给出极性、输入负载、最大负载和上升、下降各一对固定延迟与负载系数。这里两方向固定延迟均为 1.3，负载系数均为零。

解析器逐门读入，按引脚记录数和排除名单筛选，再准备函数。命令可改名和加延迟，随后替换会话里的主门库，释放依赖旧库的超级门库。最后另从文件准备 AMAP 使用的库。

## 参数

`read_genlib [-W d] [-E file] [-K n] [-nvh] library.genlib`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-W` | 0 | 指定正浮点数，给主库引脚上升和下降的固定延迟加 d。 |
| `-E` | 无 | 给出要排除的门名文件。 |
| `-K` | 0 | 限制每个门的引脚记录数。0 表示不限制。 |
| `-n` | 关 | 缩短门名和引脚名。 |
| `-v` | 关 | 显示读取过程和主库门数。 |
| `-h` | — | 显示帮助。帮助中把本项误写成详细输出。 |

## 易错点

- 需要严格限制扇入时，可为每个引脚单独写 `PIN` 或用 `-E` 明确排除门。`-K` 缺值时提示要文件名，实际需要整数。
- 切换库前先保存已映射结果。不要假定主库的筛选与延迟调整也用于另行读取的 AMAP 库。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L202) · [`Mio_CommandReadGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L393-L516)
- [`Mio_LibraryReadInternal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mioRead.c#L233-L304) 按引脚记录数筛选门。
- [`Mio_LibraryShiftDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mioUtils.c#L1230-L1243) 调整固定延迟。
- [`Mio_UpdateGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L243-L259) 替换库并释放旧数据。
