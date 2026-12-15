# `&get`

[English](../../en/commands/gia-get.md)

将 ABC 当前网络转换到 `&` 命令使用的 GIA 工作区，替换其中原有的图。

![普通工作区 · 14 个节点 → 转成与门和带极性的边 → GIA · 20 个与门 · 以 pilot.blif 为例，print_stats 仍显示原网络。用 &ps 查看刚转换得到的 GIA。](../figures/gia-get.svg)

## 何时用

普通 [`read`](read.md) 之后要试 [`&b`](gia-b.md) 或 [`&if`](gia-if.md)，先执行 `&get`。若随后要按端口名比较结果，建议用 `&get -n`。从 AIGER 文件直接读入 GIA 可用 [`&read`](gia-read.md)。

## 快速上手

```abc
read examples/pilot.blif
&get
&ps -x
print_stats
```

先看 [`&ps`](gia-ps.md) 的 20 个与节点，再看 [`print_stats`](print_stats.md) 的 14 个逻辑节点。两个工作区都能访问，各自使用不同的表示。

```abc
read examples/pilot.blif
strash
dch
&get -s
&ps -x
```

`ch = 6` 表明 [`dch`](dch.md) 得到的 6 个备选结构已经作为兄弟节点传给 GIA，可供 `&if` 使用。

## 工作原理

默认情况下，普通逻辑网络先临时做结构哈希，相同输入和极性的与节点可以共享。已有与反图（AIG）则走直接转换分支。普通逻辑网络的默认路径还会把寄存器初值归一到零，处理未知初值时可能引入额外逻辑。

组合输入（CI）包括主输入和寄存器输出，组合输出（CO）包括主输出和寄存器输入。`-n` 采集当前网络的这两组名字。`-r` 则从即将被替换的 GIA 取名，按位置套用。

## 参数

`&get [-cmnrvsh]`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-n` | 关 | 保存当前网络的 CI 和 CO 名称。 |
| `-s` | 关 | 将已有 AIG 的结构选择编码为兄弟链接。 |
| `-h` | — | 显示帮助。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-r` | 关 | 复用旧 GIA 的名称，要求两侧 CI 和 CO 数量分别相同。 |
| `-m` | 关 | 在逻辑网络转换中记录节点边界。 |
| `-c` | 关 | 在逻辑网络分支使用简单 GIA，跳过 `-m` 所用的映射表。 |
| `-v` | 关 | 请求初值归一化的详细输出。 |

## 易错点

- 帮助多写了 `<file>`。此命令直接使用当前网络。
- `-r` 只检查数量。端口重排会把旧名称分配给错误的信号。
- `-c` 和 `-m` 会就地转换原逻辑网络的节点函数。节点边界不能保证保留原库单元身份。完成 GIA 操作后用 [`&put`](gia-put.md) 取回结果。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L82) · [`Abc_CommandAbc9Get`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L901-L1039)
- [`Abc_NtkAigToGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcFunc.c#L1050-L1119) 按节点构造 GIA 并选择是否记录映射边界。
- [`Abc_NtkToDarChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L361-L400) 转换带选择的 AIG。
