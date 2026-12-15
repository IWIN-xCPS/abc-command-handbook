# `&write_cnf`

[English](../../en/commands/gia-write_cnf.md)

导出 GIA 的合取范式约束。检查输出约束方式后再交给 SAT 求解器。

![GIA 输出 → 编码约束 → 供 SAT 求解的 CNF](../figures/gia-write_cnf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&write_cnf out.cnf
```

生成文件 · `out.cnf`

输出示例

```text
CNF stats: Vars =     19. Clauses =      35. Literals =      107. Time =     0.00 sec
```

## 工作原理

示例中 35 个子句含 107 次文字出现，变量总数为 19。辅助变量也占用编号。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&write_cnf [-Kaiovh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-K <num>` | LUT 宽度，取 3 到 8 | 8 |
| `-a` | 切换是否使用新算法 | 是 |
| `-i` | 切换使用 AIG 对象编号作为 CNF 变量 | 否 |
| `-o` | 切换为各输出添加一个析取子句 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L162) · [`IoCommandWriteCnf2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2922)

处理函数中出现的符号 · [`Jf_ManDumpCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2924) · [`Mf_ManDumpCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2925) · [`Sdm_ManCanRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2980)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
