# `@map_cell`

[English](../../en/commands/sn-map_cell.md)

用 NF 对可达模块定义分别进行标准单元映射，保留层次和状态、宏单元边界。目标库须先由 `@read_lib` 核验。

![可达模块 → 按模块定义运行 NF → 层次化单元网表](../figures/sn-map_cell.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md) → [`@read_lib`](sn-read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@read_lib cells.lib
@map_cell
```

## 工作原理

某个子模块实例化十次也只需映射一次定义。要估算顶层面积，仍需将其单次实现成本按实例次数展开。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@map_cell [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 按模块定义打印进度和映射器运行时间 | — |
| `-h` | 显示用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1141) · [`Sn_CommandMapCell`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2975)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2988) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2989) · [`Sn_GenlibSignature`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2991) · [`Sn_MioBindingsStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2996) · [`Sn_MioBindingsFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2998)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [`@read_lib`](sn-read_lib.md) · [术语表](../glossary.md)
