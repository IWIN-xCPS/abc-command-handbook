# `@retime`

[English](../../en/commands/sn-retime.md)

只在时钟、复位、置位和使能控制相容的寄存器间尝试重定时，避免跨越不兼容的控制边界。

![寄存器边界 → 匹配时钟与控制信号 → 移动相容的寄存器](../figures/sn-retime.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@retime -L 2
```

## 工作原理

向后移动时，求解器要找出能产生原初态的新寄存器取值。`-i` 会跳过初态计算，已知的初值可能丢失，但复位值仍需满足原有约束。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@retime [-M module] [-L steps] [-G percent] [-C conflicts] [-abinvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 选择模块定义（默认为当前顶层），子模块保持不变 | — |
| `-L num` | 每个时钟和时钟沿域最多允许的非空指导批次（1 至 100000，默认 1000） | — |
| `-G num` | 寄存器位数上限，占输入设计寄存器位数的百分比（100 至 100000，默认 0 表示不限） | — |
| `-C num` | 每次初值或复位 SAT 查询的最大冲突数（默认 0 表示不限） | — |
| `-a` | 允许双向移动，不能与 -b 同用 | — |
| `-b` | 仅向后移动，默认仅向前移动 | — |
| `-i` | 将移动的状态视为无关项，跳过初态计算 | — |
| `-n` | 只预览，保持 SN 和 GIA 不变 | — |
| `-v` | 打印详细的 WLN 指导信息 | — |
| `-h` | 显示用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1128) · [`Sn_CommandRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1304)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1336) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1337) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1346) · [`Sn_DesignRetimeWithLimits`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1348) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1350)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
