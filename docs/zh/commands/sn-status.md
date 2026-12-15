# `@status`

[English](../../en/commands/sn-status.md)

对照 SN 版本、上次提取边界和当前 GIA，判断能否用 `@put` 或 `@put -n` 安全回填模块。

![SN 版本与 GIA → 检查保存的边界 → 能否用 @put 回填](../figures/sn-status.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md) → [`@blast`](sn-blast.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@blast -c
@status
```

## 工作原理

端口数量一致仍可能出现 `interface reordered or renamed`。程序会比较接口签名，还会分别报告 GIA 和普通映射网络是否可回填。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@status [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1145) · [`Sn_CommandStatus`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3916)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3927) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3929) · [`Sn_ManHasUserHierarchy`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3937) · [`Sn_BlastModeName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3944) · [`Gia_ManAndNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L3955)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
