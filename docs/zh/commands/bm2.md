# `bm2`

[English](../../en/commands/bm2.md)

在输入和输出两侧寻找可使网络对应的排列，先确保两边端口数量分别一致。

![核对两侧端口数 → 搜索输入输出置换 → 得到对应的端口对](../figures/bm2.svg)

## 何时用

两张网表的端口顺序不同、又不知道该怎么配对时，可以试着寻找对应关系。

## 快速上手

```abc
bm2 examples/flows/and.blif examples/flows/and.blif
```

生成文件 · `hadi.txt`

输出示例

```text
Primary input #0 is different in network 1 ( "N1:a") and in network 2 ("N2:pi0").
Abc_NtkAppend(): The union of the network PIs is computed (warning).
Warning: Procedure Abc_NtkAppend() added 2 new CIs.
…
*** Networks are equivalent ***
Runtime =     0.00 sec
```

## 工作原理

日志中的 `N2:pi0`、`N1:a` 分别属于第二和第一份网络。末尾的配对列表给出对应关系，随后才是等价结论。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
bm2 <file1> <file2>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L115) · [`Abc_CommandBm2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1698)

处理函数中出现的符号 · [`Abc_NtkPrepareTwoNtks`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1729) · [`Abc_NtkPermute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1742) · [`Abc_NtkShortNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1743) · [`Abc_ObjNamePrefix`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1746) · [`Nm_ManDeleteIdName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1747)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [术语表](../glossary.md)
