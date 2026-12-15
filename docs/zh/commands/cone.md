# `cone`

[English](../../en/commands/cone.md)

只保留驱动指定信号所需的逻辑。定位某个输出的问题时，可先抽取它的扇入锥。

![选择输出 match → 追溯到八个输入 → 仅保留此输出的逻辑锥 · match 的路径只用到 a 至 h。去掉 mux 和 parity 的逻辑锥后，不影响 match 的 k 和 sel 也随之消失。](../figures/cone.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
cone match
print_stats
```

输出示例

```text
pilot_match                   : i/o =    8/    1  lat =    0  nd =     7  edge =     14  cube =     7  lev = 7
```

## 工作原理

`match` 只依赖 `a` 到 `h`。提取后输入数从 10 变成 8，选择信号 `sel` 和奇校验输入 `k` 都消失了。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
cone [-ORN num] [-amh] <name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-O num` | 可选，要提取的组合输出编号，从 0 开始 | — |
| `-R num` | 要抽取的输出数（可选） | — |
| `-N <list>` | 可选，以逗号分隔的主输出编号列表，从 0 开始 | — |
| `-m` | 切换仅保留最大无扇出锥（MFFC）或保留完整传递扇入锥（TFI） | TFI cone |
| `-a` | 切换保留全部组合输入或仅保留结构支撑中的输入 | structural |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L127) · [`Abc_CommandCone`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1482)

处理函数中出现的符号 · [`Abc_NtkSelectPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1493) · [`Abc_NtkFindNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1573) · [`Nm_ManFindIdByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1579) · [`Abc_NtkObj`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1583) · [`Abc_NtkCreateMffc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1585)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
