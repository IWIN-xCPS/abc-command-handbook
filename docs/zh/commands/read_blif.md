# `read_blif`

[English](../../en/commands/read_blif.md)

将 BLIF 文本网表读入普通工作区，可选择保留逻辑节点或直接建立 AIG。

![pilot.blif → 读取局部真值表 → 14 个节点、19 个乘积项 · 加 -a 后，同一逻辑由 20 个二输入与节点表示。两种表示均为 7 层。](../figures/read_blif.svg)

## 何时用

普通 `.blif` 用 [`read`](read.md) 即可。需要切换解析器或直接生成与反相器图时用 `read_blif`。标准 `abc.rc` 简写为 `rl`。

## 快速上手

```abc
read_blif examples/pilot.blif
print_stats
```

默认得到 `nd = 14`、`cube = 19`、`lev = 7`。这里一个节点对应一个局部逻辑函数，一个函数可以由多行输入模式描述。

```abc
read_blif -a examples/pilot.blif
print_stats
cec examples/pilot.blif
```

`-a` 得到 `and = 20`，层数仍为 7。[`cec`](cec.md) 证实与原文件等价。日志中的 `Estimate = 39` 是估计值。

## 工作原理

### 从输入模式读出选择器

示例的 `.names sel left right mux` 指定三个输入和一个输出。`11- 1` 表示 `sel=1` 且 `left=1` 时输出为 1，`right` 任意。`0-1 1` 对应 `sel=0` 且 `right=1`。合起来就是 `mux = (sel ∧ left) ∨ (¬sel ∧ right)`。

默认的 `Io_ReadBlifMv` 按二值模式解析文本，按需展平层次，再转换成逻辑网络。`-a` 优先调用 `Io_ReadBlifAsAig`，直接从节点表建立图。选择器在前者是一个节点，在后者可拆成三个二输入与门和若干反相边。

## 参数

`read_blif [-nmach] <file>`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | BLIF 文本文件路径。 |
| `-n` | 关 | 选用不支持层次的旧解析器。 |
| `-m` | 关 | 仅在旧解析器路径保存原名称到 `*_blif_names.txt` 等文件。 |
| `-a` | 关 | 直接建立 AIG，跳过 `-n` 和 `-m` 的处理。 |
| `-c` | 开 | 控制读入后的网络检查。 |
| `-h` | — | 打印用法。 |

## 易错点

- 帮助中的 binary 指二值逻辑。使用普通 BLIF 文本。写回可用 [`write_blif`](write_blif.md)。
- `-a` 只处理有限的指令，遇到 `.end` 或 `.exdc` 即停止扫描。涉及层次或外部无关项时先用默认路径，核对日志中的跳过提示。
- 成功读取会替换当前网络并清空已有验证状态。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L126) · `io.c`
- [三条读取路径](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L517-L596) · `io.c`
- [二值 BLIF 解析器](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L119-L156) · `ioUtil.c`
- [从网表转换为逻辑网络](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L241-L306) · `ioUtil.c`
- [直接生成 AIG](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadBlifAig.c#L118-L157) · `ioReadBlifAig.c`
- [直接路径支持的指令](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioReadBlifAig.c#L518-L539) · `ioReadBlifAig.c`
- [保存和迁移名称](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcNames.c#L712-L779) · `abcNames.c`

- [Berkeley Logic Interchange Format](https://people.eecs.berkeley.edu/~alanmi/publications/other/blif.pdf) 的 Logic Gates 一节解释 `.names` 的列顺序和覆盖表。
