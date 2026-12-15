# `read_pla`

[English](../../en/commands/read_pla.md)

将 PLA 覆盖表转成逻辑网络。

![logic.pla 中的行 → 逐列收集输出为 1 的行 → 得到两个布尔函数 · 前两位是输入模式。以 10 为输入时，输出 01 表示只有或函数取值为 1。](../figures/read_pla.svg)

## 何时用

先辨别文件中的乘积项表示开集、关集还是无关集。

别名与简写 · `rp`

## 快速上手

```abc
read_pla examples/lab/logic.pla
print_stats
```

输出示例

```text
examples/lab/logic            : i/o =    2/    2  lat =    0  nd =     2  edge =      4  cube =     3  lev = 1
```

## 工作原理

按输出列收集能使该输出置 1 的输入项。例子最终产生两个输入、两个输出。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
read_pla [-zbdxch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-z` | 切换读取开集和关集 | on-set |
| `-b` | 切换把开集和关集都作为开集读入 | on-set |
| `-d` | 切换把开集和无关集都作为开集读入 | on-set |
| `-x` | 切换将乘积项按异或组合，代替普通的或 | 否 |
| `-c` | 切换读取后的网络检查 | 是 |
| `-h` | 显示命令摘要 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L135) · [`IoCommandReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1341)

处理函数中出现的符号 · [`Io_ReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1381) · [`Abc_NtkToLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1387) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1391)

[`sop`](sop.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
