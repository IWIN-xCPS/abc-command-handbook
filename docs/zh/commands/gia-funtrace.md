# `&funtrace`

[English](../../en/commands/gia-funtrace.md)

查找指定十六进制真值表对应的局部函数，也可从 AIG 文件导入要跟踪的函数集。

![目标真值表 → 比较局部函数 → 定位匹配的逻辑锥 · 三输入与门只有 111 这一行输出为 1。匹配时还可考虑输入或输出极性变化。](../figures/gia-funtrace.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&funtrace -K 3 80
```

生成文件 · `_npn_member_funcs_.data`

输出示例

```text
Nodes with matching cuts: Vector has 9 entries: { 12 13 14 15 16 17 20 23 29 }
    0 : { 12 1 2 3 }
    1 : { 13 3 4 11 }
…
    8 : { 29 9 25 26 }
Dumped 8 NPN class member functions into file "_npn_member_funcs_.data".
```

## 工作原理

十六进制 `80` 表示三输入与函数。匹配还考虑输入置换及输入、输出取反，因此 `Nodes with matching cuts` 中也可能含不同极性的实现。

真值表以每个输入组合对应的输出位描述函数。增加一个变量会让表长翻倍。

## 参数

```text
&funtrace [-CKBNM num] [-F file] [-ovh] {<truth> or <file.aig>}
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点计算的割数 | 32 |
| `-K num` | 给出 &lt;file.aig> 时使用的 LUT 大小 | 0 |
| `-B num` | 待检测 Booth 部分积的基数 | 0 |
| `-N num` | 给出 &lt;file.aig> 或 -F &lt;file> 时使用的函数数量 | 5 |
| `-M num` | 给出 &lt;file.aig> 时使用的逻辑锥数量 | 3 |
| `-F file` | 存储 NPN 等价类成员函数的文件名 | _npn_member_funcs_.data |
| `-o` | 切换是否用 AIG 输出函数代替高频割函数 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先用两输入与函数核对位序。输入置换、输入取反和输出取反都会改变编码。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L173) · [`Abc_CommandAbc9FunTrace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5468)

处理函数中出现的符号 · [`Dau_CollectNpnFunctions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5470) · [`Gia_ManMatchCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5471) · [`Abc_TruthDecRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5472) · [`Abc_TtStoreDump`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5473) · [`Dau_CollectBoothFunctions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5474)

[`read_truth`](read_truth.md) · [`print_dsd`](print_dsd.md) · [`print_io`](print_io.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
