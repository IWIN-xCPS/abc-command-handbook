# `&write`

[English](../../en/commands/gia-write.md)

把当前 GIA 写到文件，默认输出 AIGER，也可选择 Verilog、MiniAIG 或 MiniLUT。

![当前 GIA → 用 -s 写出 AIGER → 文件 compact.aig · -s 省略时间戳。把 compact.aig 读回 GIA，pilot.blif 仍有 20 个与门和 7 层逻辑。](../figures/gia-write.svg)

## 何时用

保存 `&` 命令的结果时直接写出，无需先做 [`&put`](gia-put.md)。检查结构可选 Verilog。以下命令会在工作目录写文件，请避开已有的同名文件。

## 快速上手

```abc
read examples/pilot.blif
strash
&get -n
&write -s compact.aig
&read compact.aig
&ps -x
```

`compact.aig` 省略时间戳。[`&read`](gia-read.md) 读回后仍有 20 个与节点、7 层。

```abc
read examples/pilot.blif
strash
&get -n
&write -p -a demo.v
&ps -x
```

在 `demo.v` 中查看 `module pilot` 和 `assign` 语句。`&ps` 只显示内存中的图，无法证明目标文件已成功写入。

## 工作原理

普通 AIGER 路径把原生异或展开成三个连续的私有与节点。例如 `x⊕y` 可由 `x·¬y` 和 `¬x·y` 再作或得到，或门可用一个与门加反相边实现。重新读入时 `&read -x` 可识别这种排列。Verilog 分支则按参数选择门实例或连续赋值。

## 参数

`&write [-upqicabmlnrsvh] file`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-p` | 关 | 输出 Verilog，默认用与门、非门表示。 |
| `-a` | 关 | 在 `-p` 分支使用连续赋值。 |
| `-s` | 关 | 普通 AIGER 输出省略时间戳注释。 |
| `-m` | 关 | 写 MiniAIG。 |
| `-l` | 关 | 写 MiniLUT，需要现有 LUT 映射。 |
| `-h` | — | 显示用法，命令写作 `&w`。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-u` | 关 | 先展开原生异或和多路器，再以规范化结构写简化 AIGER。 |
| `-q` | 关 | 输出使用与非门的 Verilog。 |
| `-i` | 关 | 在 `-p` 路径请求接口模块。 |
| `-c` | 关 | 在 `-p` 路径选用组合接口写出函数。 |
| `-b` | 关 | 在常规 `-p` 写出路径请求额外缓冲器。 |
| `-n` | 关 | 在普通 AIGER 的注释标识 `c` 后增加换行。 |
| `-r` | 关 | 解析器接受但帮助省略，Verilog 分发函数未使用此反序标志。 |
| `-v` | 关 | 请求 `-u` 规范化细节。 |

## 易错点

- 文件后缀不能选择写入格式。多个格式选项的优先级依次为 `-u`、`-q`、`-p`、`-m`、`-l`、普通 AIGER。
- 写 `-l` 前先用 [`&if`](gia-if.md) 映射并用 [`&ps`](gia-ps.md) 确认有映射。转换器会断言映射存在。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L99) · [`Abc_CommandAbc9Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L1761-L1884)
- [`Gia_AigerWriteS`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAiger.c#L2029-L2055) 普通写出路径与注释处理。
- [`Gia_ManDumpVerilog`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L1467-L1490) 选择 Verilog 输出方式。
- [`Gia_ManToMiniLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMini.c#L411-L423) 检查 LUT 映射。

[AIGER 格式说明](https://fmv.jku.at/aiger/FORMAT) 解释文件头、文字编码和二进制与门记录。
