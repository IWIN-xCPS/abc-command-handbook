# `pa_rw`

[English](../../en/commands/pa_rw.md)

在已布局的与反图上检查四输入割的等价改写，把几何信息纳入局部实现选择。

![四输入割 → 结合位置评分 → 比较 pilot 的线长估计 · pa_rw 和 pa_rf 都留下 20 个节点，不同布局却会改变各条网的外接矩形。](../figures/pa_rw.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`pa_place`](pa_place.md)

## 快速上手

```abc
read examples/pilot.blif
strash
pa_place
pa_rw -v
pa_stats
```

输出示例

```text
pa_rw: nodes = 20  HPWL = 22.076  overflow = 0.4194
pa_stats: nodes = 20  HPWL = 22.076  overflow = 0.4194
```

## 工作原理

本例重写和 `pa_rf` 都保留 20 个节点。重写后的 HPWL 为 22.076，略低于重构的 22.796，说明节点数相同也能有不同的布线估计。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
pa_rw [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 帮助记录 · 切换将新节点对齐到 pa_strash 继承的映射单元簇 | 否 |
| `-v` | 帮助记录 · 切换详细输出 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L387) · [`Pa_CommandRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L288)

处理函数中出现的符号 · [`Pa_RunOperator`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L290)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`pa_place`](pa_place.md) · [术语表](../glossary.md)
