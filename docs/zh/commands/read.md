# `read`

[English](../../en/commands/read.md)

按扩展名选择读取器，把电路文件载入 ABC。通常它会替换当前网络。要把示例电路复制到 ABC9 的 `&` 工作区，先执行 `strash`，再执行 `&get`。只有特定网表才能用 `-g` 直接读入。

![pilot.blif → 按后缀选择读取器 → 当前网络 · 默认读入后，print_stats 显示 10 个输入、3 个输出且无锁存器。要把这个 BLIF 电路复制到 GIA，先执行 strash，再执行 &get。](../figures/read.svg)

## 何时用

手头有 BLIF、BENCH、AIGER 或 ABC 支持的结构化 Verilog 文件时，从这里开始。先看端口和寄存器数量是否符合预期，再做优化。标准 `abc.rc` 中的 `r` 是 `read` 的简写。

## 快速上手

**读入普通网络。** 在手册根目录启动 ABC，执行以下命令。

```abc
read examples/pilot.blif
print_stats
```

示例显示 `i/o = 10/3` 和 `lat = 0`，即 10 个输入、3 个输出、0 个锁存器。若下一步要运行 [`rewrite`](rewrite.md)，先用 [`strash`](strash.md) 转成与反相器图（AIG）。

**把普通 BLIF 交给 ABC9。** 先在普通工作区读入并转换，再用 `&get` 复制到另一个工作区。

```abc
read examples/pilot.blif
strash
&get
&ps
```

这里用 `&ps` 查看 GIA（ABC9 的数组式 AIG）。`print_stats` 仍查询普通工作区。两边的网络可以独立变化。

## 工作原理

ABC 根据文件名后缀选择解析器。例如，`.blif` 先生成网表，常规路径会按需展平层次，再转换成逻辑网络。`.aig` 可以直接得到 AIG。读入普通电路成功后，ABC 用新网络替换旧网络并清除旧的验证状态。`-g` 走独立的网表展平路径。

### 从文件中的一行读懂统计量

在 `examples/pilot.blif` 中，`.names a b ab` 后面的 `11 1` 说明只有 `a`、`b` 同时为 1 时 `ab` 才为 1。沿着文件读到 `match`，可以数出从 `a` 到 `match` 串联的 7 个与门。这是第一例 `lev = 7` 的一条具体路径。`lev` 数的是逻辑层数，无法直接换算成纳秒。

第一例看到 `nd = 14`，第二例转换后看到 `and = 20`。一个 BLIF 节点可以表示三输入选择器等复杂函数，AIG 则将它分解为二输入与节点和反相边。比较优化效果时应保持表示方式一致。若关心功能是否改变，用 [`cec`](cec.md) 与原文件比较。

### 何时直接指定读取器

- [`read_blif`](read_blif.md) 可用 `-a` 从简单、扁平的 BLIF 直接构造 AIG。
- [`read_aiger`](read_aiger.md) 直接恢复二进制 AIGER 中的图，读后优先核对寄存器初值与端口名。
- [`read_verilog`](read_verilog.md) 适合受支持的结构化网表。若文件有多个候选顶层，留意日志中实际选中的模块。

## 参数

用法为 `read [-mcbgh] <file>`。布尔选项每出现一次就反转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `<file>` | 必填 | 一个文件路径。常见后缀有 `.blif`、`.bench`、`.aig`、`.v`。 |
| `-m` | 关 | 读入映射后的 Verilog。常规路径要求已加载匹配的门库。 |
| `-c` | 开 | 切换读入检查。指定一次会关闭检查。 |
| `-b` | 关 | 常规网表路径用屏障缓冲器（barrier buffers）表示层次边界。 |
| `-g` | 关 | 展平网表并更新 `&` 工作区。这条路径不使用 `-b` 的转换步骤。 |
| `-h` | — | 打印用法。 |

## 易错点

- **读入失败后仍能看到统计。** 某些错误路径会返回 0 并保留旧网络。检查读入日志、网络名和端口数。
- **后缀影响动作。** 使用小写后缀。`.lib` 会转给 `read_lib`，`.c` 和 `.script` 会转给脚本别名 `so`，形如 `run.s` 的路径会调用 `source -x`。只读取可信文件。
- **`-g` 只适用于特定网表。** 展平器要求组合网表，且每个节点的局部函数已用 AIG 表示。常规 BLIF 和 `.aig` 输入可能触发断言。优先采用上面的 `&get` 流程。
- 此版本 `read -h` 中 `-g` 的状态误用了 `-b` 的变量。两个开关都默认关闭，解析时彼此独立。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L122) · [参数、分派和工作区更新](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L212-L338)
- [扩展名与解析器](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L47-L177) · [普通网络转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/ioUtil.c#L241-L306)
- [GIA 展平器](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcHieGia.c#L356-L474) · [局部函数要求](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcHieGia.c#L57-L75)
