# `&put`

[English](../../en/commands/gia-put.md)

从 GIA 重建并替换 ABC 的普通当前网络，让后续普通命令使用 `&` 工作区里的结果。

![由 &b 平衡后的 GIA → 重建普通 ABC 网络 → 用 print_stats 查看 · 在 &b 前用 &get -n 保存名称，&put 后 pilot.blif 的输出仍为 match、mux 和 parity。](../figures/gia-put.svg)

## 何时用

在 [`&b`](gia-b.md)、[`&if`](gia-if.md) 或 [`&nf`](gia-nf.md) 后要用 [`print_stats`](print_stats.md) 查看结果时执行。只查看 GIA 用 [`&ps`](gia-ps.md) 即可。

## 快速上手

```abc
read examples/pilot.blif
strash
&get -n
&b
&put
print_io
print_stats
```

端口仍叫 `match`、`mux` 和 `parity`，因为 [`&get -n`](gia-get.md) 保存了名称。平衡后的普通网络有 20 个与节点、5 层。

```abc
read examples/pilot.blif
strash
&get -n
&if -K 4
&put -o
print_stats
```

这次得到 7 个逻辑节点、24 条边、3 层。`-o` 允许在需要分离输出时使用缓冲器，本例无需给每个输出额外加一级。

## 工作原理

默认路径根据 GIA 保存的信息决定重建方式。

- 有单元映射时，按库门和极性重建连接。保留映射时使用的门库，直到完成转换。
- 有查找表（LUT）映射或原生多路器时，重建逻辑节点。一个 LUT 可以覆盖多个与节点。
- 普通与反图（AIG）直接转换。含悬空候选的图另走结构选择分支。

最后尽可能恢复端口名、寄存器初值和边界时序信息，再替换当前网络并默认清除验证状态。

## 参数

`&put [-seiovh]`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-o` | 关 | 映射转换时可用缓冲器分离组合输出。 |
| `-s` | 开 | 切换清除验证状态的行为。指定一次可保留旧状态。 |
| `-e` | 关 | 优先走寄存器使能多路器提取分支。 |
| `-i` | 关 | 在 LUT 分支检查五输入 LUT 可按与分解的极性。 |
| `-v` | 关 | 请求 LUT 转换细节。 |
| `-h` | — | 显示帮助。 |

## 易错点

- 转换会替换原来的普通网络。要保留它，请先保存设计。
- 内部节点名不会随图转回。按名称验证前用 [`print_io`](print_io.md) 检查接口。
- `-s` 保留下来的验证状态可能对应旧设计。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L83) · [`Abc_CommandAbc9Put`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1052-L1232)
- [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L597-L644) 重建普通 AIG。
- [`Abc_NtkFromMappedGia2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1107-L1118) 选择 LUT 转换参数。
- [`Abc_NtkFromCellMappedGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1154-L1235) 按单元映射建网。
