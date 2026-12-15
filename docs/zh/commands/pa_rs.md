# `pa_rs`

[English](../../en/commands/pa_rs.md)

结合节点位置做重代入，在八输入割上尝试复用现有信号，每次最多新增两个节点。

![八输入割 → 结合位置复用信号 → 最多新增两个节点](../figures/pa_rs.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## 快速上手

```abc
read examples/pilot.blif
strash
pa_place
pa_rs -v
pa_stats
```

输出示例

```text
pa_rs: nodes = 19  HPWL = 39.042  overflow = 0.1454
pa_stats: nodes = 19  HPWL = 39.042  overflow = 0.1454
```

## 工作原理

示例重代入后节点从 20 减到 19，HPWL 从 46.248 降到 39.042。少建一个节点仍可能让其他信号承担更多扇出，需一并查看溢出。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
pa_rs [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 帮助记录 · 切换将新节点对齐到 pa_strash 继承的映射单元簇 | 否 |
| `-v` | 帮助记录 · 切换详细输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L386) · [`Pa_CommandResubstitute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L272)

处理函数中出现的符号 · [`Pa_RunOperator`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L274)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [术语表](../glossary.md)
