# `pa_rf`

[English](../../en/commands/pa_rf.md)

根据已有布局重新分解局部逻辑。搜索使用十输入节点和十六输入锥的边界。

![已布局逻辑锥 → 结合位置重构 → 新的局部分解](../figures/pa_rf.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## 快速上手

```abc
read examples/pilot.blif
strash
pa_place
pa_rf -v
pa_stats
```

输出示例

```text
pa_rf: nodes = 20  HPWL = 22.796  overflow = 0.4505
pa_stats: nodes = 20  HPWL = 22.796  overflow = 0.4505
```

## 工作原理

示例重构后仍是 20 个节点，HPWL 从 46.248 降至 22.796，但溢出从 0.0990 升至 0.4505。线长缩短的同时，局部密度压力变大了。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
pa_rf [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 帮助记录 · 切换将新节点对齐到 pa_strash 继承的映射单元簇 | 否 |
| `-v` | 帮助记录 · 切换详细输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L388) · [`Pa_CommandRefactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L304)

处理函数中出现的符号 · [`Pa_RunOperator`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L306)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [术语表](../glossary.md)
