# `@check`

[English](../../en/commands/sn-check.md)

对整个 SN 设计做结构一致性检查。修改层次或回填模块后可先排查连接问题，功能仍需单独验证。

![SN 层次设计 → 检查连接 → 结构一致性](../figures/sn-check.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@check -v
```

## 工作原理

`-v` 会逐模块显示检查摘要。看到 `SN design is consistent` 后，若仍怀疑端口顺序有误，可对变换前后的同一顶层另做等价检查。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@check [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印逐模块及整设计摘要 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1122) · [`Sn_CommandCheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1589)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1602) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1604)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
