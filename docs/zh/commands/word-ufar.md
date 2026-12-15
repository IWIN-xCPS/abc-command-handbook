# `%ufar`

[English](../../en/commands/word-ufar.md)

在现有字级设计上运行 UFAR 验证流程，用未解释函数抽象运算。空工作区会在解析选项之前返回。

![从乘法器开始 → 抽象成 z = f(x,y) → 相同输入要求相同结果 · 抽象函数保留相同参数得到相同结果的约束。候选反例仍可能违反实际乘法规则。](../figures/word-ufar.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

```abc
%read examples/lab/products.v
%ufar --timeout 3
```

输出示例

```text
products : i/o =     12/      1  and =     227  lev =   20 (  20.00)  mem = 0.00 MB
CEX:1100:a@0
CEX:0110:b@0
CEX:0000:c@0
UIF_PROVE : Falsified by UIF (SAT).
UIF_PROVE : Time = 0.070221 sec
```

## 工作原理

未解释函数保留相同输入产生相同输出的关系。需要时再恢复具体运算的位级语义。示例检查 `a * b` 与 `a * c` 是否总相等。取 `a = b = 1`、`c = 0` 就能推翻等式。`Falsified` 表示找到了反例。默认会组合两个输出进行比较，传入 `--miter` 会关闭这一步。若只看乘法器分布，重新读入设计后运行 `%ufar --miter --crossstats`，左右锥各有一个乘法器。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%ufar
```

先载入字级设计。带值选项如 `--timeout 3` 需要单独的参数，开关会翻转初始值。

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `--adder` | 把加法器也纳入抽象范围 | 否 |
| `--allwb` | 初始时展开所有运算的具体逻辑，跳过初始抽象 | 否 |
| `--cbawb` | 根据反例选择要展开的运算 | 否 |
| `--cexmin` | 缩减反例 | 是 |
| `--crossonly` | 仅在比较电路左右锥之间建立未解释函数对 | 否 |
| `--crossstats` | 输出左右锥及共享部分的乘法器计数后退出。需要保留两个输出 | 否 |
| `--dump str` | 指定设计导出的文件名 | 无 |
| `--dump-abs str` | 指定抽象设计的输出文件 | 无 |
| `--dump-first-aig str` | 写出首个按位展开的 AIG 后退出 | 无 |
| `--dump-log str` | 把状态日志写到指定文件 | 无 |
| `--dump_states str` | 指定状态输出文件 | 无 |
| `--exp int` | 设置实验模式编号 | -1 |
| `--grey` | 加入部分具体化的约束 | 否 |
| `--grey2 float` | 设置部分具体化的阈值 | 0.000000 |
| `--initallpairs num` | 运算数不超过给定值时预先加入所有兼容对，0 表示关闭 | 0 |
| `--initnear num` | 从离输出最近的若干乘法器中预选配对 | 0 |
| `--lazysim` | 按仿真结果选择要加入的函数对 | 是 |
| `--miter` | 翻转是否构造比较电路。指定此项会关闭默认的输出比较 | 是 |
| `--norm` | 规范化数据类型 | 是 |
| `--onewb int` | 设置单个运算具体化的策略 | -1 |
| `--pba_uif` | 根据证明细化函数对 | 否 |
| `--pbacex` | 结合证明与反例进行细化 | 否 |
| `--pbasim` | 结合证明与仿真进行细化 | 否 |
| `--profile` | 打印各阶段耗时分布 | 否 |
| `--read_states str` | 从文件读取状态 | 无 |
| `--satmin` | 在基于证明的抽象中使用 SAT 最小化 | 否 |
| `--seq num` | 设置向前回看的时间帧数，0 表示关闭时序抽象 | 0 |
| `--sim str` | 传入仿真配置 | 无 |
| `--syn` | 使用简单逻辑综合 | 否 |
| `--timeout num` | 限制运行时间，单位为秒 | 65536 |
| `--under num` | 尝试指定规模的欠近似 | -1 |
| `-v num` | 设置日志详细级别 | 0 |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L308) · [`Abc_CommandProveUsingUif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L519) · [参数解析](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L157) · [参数处理](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L192)

处理函数中出现的符号 · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L522) · [`Ufar_AddOptions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L534) · [`Ufar_ApplyOptions`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L541) · [`Ufar_GetStatusName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L548) · [`Wlc_NtkPoNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/ufar/UfarCmd.cpp#L559)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
