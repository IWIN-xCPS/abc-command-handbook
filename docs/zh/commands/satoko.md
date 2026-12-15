# `satoko`

[English](../../en/commands/satoko.md)

读取 DIMACS 文件并直接调用 Satoko 求解，便于脱离当前网络检查现有 CNF。

![DIMACS 子句 2 0 → 强制 x₂ 为真 → 1 -2 0 进而要求 x₁ 为真 · 将 x₂ = 1 代入 x₁ ∨ ¬x₂ 后仅剩 x₁。两个变量都取 1 即可满足该文件。](../figures/satoko.svg)

## 何时用

手里已有 DIMACS 格式的 CNF 文件，想直接判断约束有没有解时使用。

## 快速上手

```abc
satoko examples/lab/tiny.cnf
```

输出示例

```text
SATISFIABLE    Time =     0.00 sec
```

## 工作原理

小文件的单位子句 `2 0` 强制变量 2 为真，`1 -2 0` 再强制变量 1 为真，所以两条子句可同时满足。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
satoko [-CPDEFGHIJKLMNOQRS num] [-hv]<file>.cnf
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 帮助记录 · 冲突次数上限 | 0 |
| `-P num` | 帮助记录 · 传播次数上限 | 0 |
| `-D num` | 帮助记录 · 重启启发式策略中用于强制重启的常量 | 0.800000 |
| `-E num` | 帮助记录 · 重启启发式策略中用于阻止重启的常量 | 1.400000 |
| `-F num` | 帮助记录 · 开始阻止重启所需的最低冲突次数 | 10000 |
| `-G num` | 帮助记录 · 统计 LBD 移动平均值的队列长度，用于强制重启 | 50 |
| `-H num` | 帮助记录 · 统计赋值轨迹长度移动平均值的队列长度，用于阻止重启 | 5000 |
| `-I num` | 帮助记录 · 首次精简子句库前的冲突次数 | 2000 |
| `-J num` | 帮助记录 · 子句库精简间隔的增量 | 300 |
| `-K num` | 帮助记录 · 子句库精简间隔的特殊增量 | 1000 |
| `-L num` | 帮助记录 · LBD 低于该阈值的子句在本轮免于删除 | 30 |
| `-M num` | 帮助记录 · 删除学习子句的百分比 | 50 |
| `-N num` | 帮助记录 · 子句库中垃圾数据所占的百分比上限 | 30 |
| `-O num` | 帮助记录 · 二元归结允许的子句长度上限 | 30 |
| `-Q num` | 帮助记录 · 二元归结要求的最低子句 LBD | 6 |
| `-R num` | 帮助记录 · 使用浮点子句活跃度时的子句活跃度衰减因子 | 0.000000 |
| `-S num` | 帮助记录 · 变量活跃度衰减因子 | 0.950000 |
| `-v` | 帮助记录 · 打印详细信息 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L82) · [`Abc_CommandSatoko`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L944)

处理函数中出现的符号 · [`Cmd_DeriveOptionFromSettings`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L946)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
