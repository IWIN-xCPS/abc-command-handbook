# `&nf`

[English](../../en/commands/gia-nf.md)

把 GIA 的组合逻辑映射到已加载的标准单元库，在图中记录选中的门和引脚连接。

![GIA 与标准单元库 → 将割匹配到单元 → 绑定门和引脚 · 用 teaching.genlib 映射 pilot.blif 得到 15 个单元。执行 &put 后，print_stats 显示面积 21.50、延迟 4.90。](../figures/gia-nf.svg)

## 何时用

已经在 `&` 工作区完成优化，想比较门面积与延迟时用。先用 [`read_genlib`](read_genlib.md) 加载门库。普通当前网络可试 [`map`](map.md)，FPGA 查找表（LUT）目标用 [`&if`](gia-if.md)。

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get -n
&nf
&put
print_stats
```

[`&put`](gia-put.md) 根据单元映射重建普通网络。教学库下有 15 个单元，面积 21.50、延迟 4.90、5 层。

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get -n
&nf -K 2
&put
print_stats
```

只允许最多两个边界信号的割，结果变为 21 个单元、面积 22.00、延迟 5.50、7 层。`-K 2` 排除了可直接匹配 `AND3` 和三输入 `MUX2` 的割。

## 工作原理

### 判断一个割能不能用

一个割把根节点和它所依赖的上游信号分开。NF 枚举有界的优先割，计算割上函数的真值表，再查门库的可用匹配。假设割上有三个变量，`a·b·c` 可以匹配教学库的 `AND3`。三输入异或在这个库里没有直接实现，即使 `-K 6` 也需要分成多个门。

### 在时限内回收面积

映射器为正反极性保留候选，首先按延迟选择，再根据从输出反推的要求时间和预计共享程度更新匹配。面积流按预计使用次数分摊上游成本。后续精确面积轮按当前覆盖中真正增加或消失的单元计费。最后为每个使用的极性写入输入信号和门编号。`-v` 中可看 `Delay`、`Area` 和 `Ela` 各轮。

## 参数

`&nf [-K k] [-C c] [-F n] [-A n] [-R n] [-L n] [-E n] [-D n] [-Q n] [-M n] [-W n] [-Z file] [-akpqfvwh]`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-K` | 6 | 割的最大叶数，2 至 6。 |
| `-C` | 16 | 每节点优先割预算，入口接受 1 至 32，建议留足多个候选。 |
| `-F` | 4 | 初始映射轮数，首轮优先延迟，其余用面积流。建议至少一轮。 |
| `-A` | 2 | 局部精确面积轮数，无需 `-a`。可设 0 关闭。 |
| `-D` | 自动 | 正整数延迟目标。 |
| `-R` | 0 | 未指定目标时按百分比放宽延迟。 |
| `-v` | 关 | 打印各轮质量与用时。 |
| `-h` | — | 显示用法。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-k` | 关 | 先提取异或和多路器。存在结构选择或时序管理器时禁用。 |
| `-L` | 3 | 粗化时的扇出限制。帮助建议至少 2，解析器接受非负整数。 |
| `-E` | 0 | 多输入割的估价为叶数加 n。帮助建议 0 至 100，入口只检查非负。 |
| `-Q` | 0 | 内部要求时间的宽松量，以反相器延迟为单位。 |
| `-p` | 关 | 保留更多引脚排列，适合引脚延迟不对称的库。 |
| `-q` | 关 | 未开 `-p` 时更积极地合并匹配。 |
| `-f` | 关 | 按面积和引脚代价筛除劣势匹配。 |
| `-Z` | 无 | 把内部匹配信息写到指定文件。 |
| `-M` | 0 | 配合 `-Z`，正数限制每个位置的匹配数并输出 `.bin` 和 `.gates`。 |
| `-a` | 关 | 置位实验性面积标志。此版本 SAT 映射分支已注释。 |
| `-W` | 5 | 未列入帮助的详细输出上限，NF 主流程未使用。 |
| `-w` | 关 | 设置更详细输出标志，相关的调试打印已注释。 |

## 易错点

- 帮助把 `-K` 称为 LUT 大小，实际目标依然是库中的标准单元。`-K` 扩大候选范围不能补全缺失的门。
- 取回结果前不要更换门库，门编号依赖当前库。示例数值仅用于比较教学模型。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L93) · [`Abc_CommandAbc9Nf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2146-L2371)
- [`Nf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L2690-L2718) 初始化轮数和匹配策略。
- [`Nf_StoCreateGateAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L192-L254) 筛选引脚和极性匹配。
- [`Nf_CutArea`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L847-L869) 计算割估价。
- [`Nf_ManSetOutputRequireds`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L1467-L1508) 确定输出要求时间。
- [`Nf_ManPerformMappingIntTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L2724-L2818) 执行割枚举、面积流和精确面积轮。
- [`Nf_ManDeriveMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L2416-L2468) 保存单元覆盖及可选匹配文件。
