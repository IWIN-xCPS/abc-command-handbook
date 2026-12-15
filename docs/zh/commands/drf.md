# `drf`

[English](../../en/commands/drf.md)

从当前 AIG 的局部真值表重新提取公因子，比较新旧实现的实际节点代价。

![收集可删除的逻辑锥 → 对函数和反函数分别提取因子 → 比较新增与节点的开销 · 把 ab ∨ ac 化为 a∧(b∨c)，若原来的两个乘积项都可删除且其他共享关系不变，就能省下一个与节点。](../figures/drf.svg)

## 何时用

先用 [`strash`](strash.md) 建立结构哈希 AIG。若 [`drw`](drw.md) 的小割库重写已难以省节点，可试 `drf` 的较大割。先跑默认设置，再分别评估放宽增益要求与扩大边界的影响。

## 快速上手

```abc
read examples/pilot.blif
strash
print_stats
drf -z -v
print_stats
```

这里先允许零增益。`Used = 8` 而 `Gain = 0`，说明采纳了替换，AND 数仍为 20。`lev` 从 7 降到 4。

```abc
read examples/pilot.blif
strash
print_stats
drf -z -e -v
print_stats
```

保持 `-z`，只增加 `-e`。此时 `Extended = 11`、`Used = 8`、`Gain = 1`。扩展了 11 次边界，最终省下 1 个 AND，仍是 4 层。

## 工作原理

### 先找有机会释放的节点

如果移除一个根节点，连带失去全部用户的上游逻辑构成它的最大无扇出锥（MFFC，计入根）。DAR 收集这片区域时设有层级下界 `max(0, 根层级 − 10)`。规模小于 `-M` 时跳过。边界信号多于 `-K` 时，改找一个偏好路径重新汇合的割。边界较小时，`-e` 可以再试一个向输入方向延伸的割。

### 再问哪种分解真能省门

把割叶视为变量，分别为根函数和它的反函数求不可冗余的积之和（ISOP），做因式分解，再恢复原极性。AIG 可以通过边取反表示 OR，所以 `(a ∧ b) ∨ (a ∧ c)` 用 3 个 AND，提取公因子得到 `a ∧ (b ∨ c)` 后只用 2 个。

这个节省假设两个旧乘积都能删除。若它们还各自驱动其他输出，只能释放原来的 OR。新方案若须新建 2 个节点，就会净增加 1 个，即使加 `-z` 也不会接受。

## 参数

`drf [-M n] [-K n] [-C n] [-elzvwh]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-M` | 2 | 值得尝试的最小 MFFC 节点数。 |
| `-K` | 12 | 局部割最多允许的叶子数，范围 4–15。 |
| `-C` | 5 | 预留的割槽位数。建议保留默认值，至少取 2。 |
| `-e` | 关 | 条件允许时，尝试向 MFFC 边界外再扩一个割。 |
| `-l` | 关 | 开启层级约束。 |
| `-z` | 关 | 允许净省 0 个 AND 的替换。 |
| `-v` | 关 | 报告尝试数、扩展数、采纳数和增益。 |
| `-w` | 关 | 设置更详细输出标志。本版主流程未用此标志增加输出。 |
| `-h` | — | 显示用法。 |

帮助将 `-C` 描述为尝试割数上限。此版主循环固定访问槽 0 和 1，因此不宜传入 0 或 1。增大它也不会自动枚举更多割。

## 易错点

- [`refactor`](refactor.md) 的 `-M` 约束净节省数，`drf -M` 筛选的是待处理区域大小。两条命令的 `-l` 默认状态也相反。
- 每个割的真值表含 `2ᴷ` 个赋值。把上限从 12 加到 15，最大赋值数从 4096 增到 32768。优先查看 `Extended` 和 `Gain`，再决定是否扩大搜索。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L117)
- [Abc_CommandDRefactor 检查范围与输入](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1574-L1681)
- [Abc_NtkDRefactor 转换并返回网络](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1784-L1807)
- [默认值、割和真值表存储](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L85-L125)
- [Dar_ManRefactor 筛选 MFFC、扩展割并决定替换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L496-L595)
- [Dar_ManRefactorTryCuts 对两种极性做因式分解](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L359-L461)
- [Dar_RefactTryGraph 估算新节点与层级](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darRefact.c#L228-L290)
