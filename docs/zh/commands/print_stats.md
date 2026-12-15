# `print_stats`

[English](../../en/commands/print_stats.md)

查看 ABC 普通当前网络的规模与深度，输出字段随网络表示而变化。

![SOP 或 AIG → 按表示方式计数 → nd 或 and 以及 lev · 对 pilot.blif 执行 strash 后，14 个 SOP 节点转为 20 个二输入与节点。深度仍为 7 层。](../figures/print_stats.svg)

## 何时用

在读入、优化和映射后各查一次，先认清计数单位，再比较前后结果。要检查 `&` 工作区里的 GIA，改用 [`&ps`](gia-ps.md)。

加载 `abc.rc` 后可用 `ps`，`psb` 展开为 `print_stats -b`。

## 快速上手

```abc
read examples/pilot.blif
print_stats -f
strash
print_stats
```

第一行是与或式（SOP）网络，14 个节点、19 个乘积项、34 个文字。做 [`strash`](strash.md) 后得到 20 个二输入与节点。两行都是 7 层。

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
```

用教学库 [`map`](map.md) 后，13 个节点表示单元实例，面积 20.00、延迟 4.90、4 层。

## 工作原理

`i/o` 统计主输入和主输出，`lat` 统计锁存器。逻辑网络的 `edge` 是扇入连接总数，`nd` 是节点数。比如 `a·b + a·c` 占一个 SOP 节点，含两个乘积项和四个文字。提取公因子得到 `a·(b+c)` 只要三个文字。`-f` 用来观察这一差别，示例的两种文字数恰好相同。与反图（AIG）则以 `and` 统计基本运算。

## 参数

`print_stats [-fbdltmpgscuh]`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-f` | 关 | 在 SOP 统计中加上文字数及因式分解后的文字数。 |
| `-m` | 关 | 结构哈希 AIG 上改报异或、多路器和与门的统计。 |
| `-l` | 关 | 逻辑网络上按已加载的 LUT 库计算延迟。 |
| `-u` | 关 | 显示内存估计。 |
| `-t` | 关 | 显示阶段和累计时间，并重置阶段计时。 |
| `-h` | — | 显示帮助。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-s` | 关 | 计算 `nd` 时排除单输入节点。 |
| `-c` | 关 | 计算 `nd` 时只保留扇入数大于一的节点。 |
| `-p` | 关 | 估计开关活动相关功耗指标。 |
| `-g` | 关 | 估计毛刺造成的额外功耗比例，限最大扇入不超过 6 的逻辑网络。 |
| `-b` | 关 | 比较逻辑网络并将更优者写到以 `_best.blif` 结尾的文件。 |
| `-d` | 关 | 解析器接受，当前版本写统计文件的代码已被注释。 |

## 易错点

- 帮助把 `-s` 和 `-c` 写成按输出数过滤，代码看的是输入数。`-b` 可能覆盖已有文件，比较时依次看深度、锁存器数、边数。
- `lev` 要按当前表示理解。想定位最深的输出，用 [`print_level`](print_level.md)。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L93) · [`Abc_CommandPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L153-L263)
- [`Abc_NtkPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L292-L431) 按网络类型选择统计字段。
- [`Abc_NtkGetBufNum / Abc_NtkGetLargeNodeNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L423-L451) 核对扇入数口径。
- [`Abc_NtkCompareAndSaveBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L90-L144) 比较并生成输出路径。
