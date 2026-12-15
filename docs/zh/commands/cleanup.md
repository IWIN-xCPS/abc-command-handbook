# `cleanup`

[English](../../en/commands/cleanup.md)

`cleanup` 在逻辑网络上删除悬空逻辑，在结构哈希 AIG 上则默认删除无用输入和恒零输出，并重建端口名。

![下方与节点没有用户 → 从输出反向追踪 → 保留可达的上支路 · 图中是逻辑网络，下方与节点不影响任何输出。在结构哈希 AIG 上，这条命令还可删除无用输入和恒零输出。](../figures/cleanup.svg)

## 何时用

要保持原始接口并删除悬空逻辑，先确认是逻辑网络，在 [`strash`](strash.md) 之前使用 `cleanup`（短名 `cl`）。转成 AIG 后，只有允许端口变化时才使用它。需要传播常量或消去缓冲器时，参见 [`sweep`](sweep.md)。

## 快速上手

```abc
read examples/pilot.blif
print_stats
cleanup
print_stats
```

这个逻辑网络的节点都能到达输出。`Cleanup removed 0 dangling nodes.` 与两次 `nd = 14` 一致。

```abc
read examples/pilot.blif
strash
print_io
cleanup
print_io
print_stats
```

转成 AIG 后再运行。日志显示两类端口都删除了 0 个，但 `print_io` 显示输入 `a` 变成 `pi0`，输出 `match` 变成 `po0`。只看 `i/o = 10/3` 会漏掉这个变化。

## 工作原理

### 同一条命令处理两个不同的问题

在逻辑网络中，从组合输出反向遍历，标记计算这些输出所需的节点。未被访问的内部节点可以删除。比如 `t = a ∧ b` 没有任何用户，删去 `t` 不影响输出。此路径忽略 `-i` 和 `-o`。

在结构哈希 AIG 中，ABC 先检查没有扇出的主输入，再检查直接由常量 0 驱动的主输出。假设输入是 `a, b, c`，输出是 `a ∧ b`、`0`、`1`，且 `c` 未使用。默认会删除 `c` 与第二个输出，保留恒 1 输出。寄存器的输入和输出不属于这两类可删除端口。

| 在 AIG 上执行 | 保留哪些接口 |
|---|---|
| `cleanup -i` | 保留全部主输入，仍删恒零主输出。 |
| `cleanup -o` | 保留全部主输出，仍删无扇出主输入。 |
| `cleanup -i -o` | 两项都关闭，打印提示并复制网络。 |

前两种仍会重新命名端口。

## 参数

`cleanup [-iovh]`。开关每指定一次就反转一次。

| 参数 | 默认值 | 作用 |
|---|---|---|
| `-i` | 开 | 删除无扇出的主输入，传一次可保留这些输入。仅 AIG。 |
| `-o` | 开 | 删除常量 0 驱动的主输出，传一次可保留这些输出。仅 AIG。 |
| `-v` | 开 | 打印删除数量，传一次静默。 |
| `-h` | — | 显示用法。 |

## 易错点

- 依赖端口名的约束、测试向量和验证脚本都可能需要调整。保留原输入文件以及运行前后的 `print_io` 结果。
- 例二已核对接口数量和顺序，因此可以用 [`cec -n examples/pilot.blif`](cec.md) 按位置比较。若端口已删减或顺序不明，先建立正确对应关系，不能直接套用 `-n`。

## 源码与延伸阅读

- [短名 cl](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L30)
- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L106)
- [Abc_CommandCleanup 按网络类型分派](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L343-L417)
- [Abc_NtkCleanup 删除悬空逻辑](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L478-L489)
- [Abc_NtkDarCleanupAig 选择端口处理步骤](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L4734-L4757)
- [Aig_ManCiCleanup 和 Aig_ManCoCleanup 筛选端口](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/aig/aigMan.c#L314-L365)
- [Abc_NtkFromAigPhase 重建网络和端口名](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L597-L659)
