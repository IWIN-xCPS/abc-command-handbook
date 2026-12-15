# `@map_mem`

[English](../../en/commands/sn-map_mem.md)

将存储器映射到 UltraScale+ 存储原语。希望使用专用存储资源时，在展开数组为寄存器之前执行。

![存储阵列 → 匹配专用存储资源 → UltraScale+ 原语](../figures/sn-map_mem.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@map_mem -v
```

## 工作原理

选择 RAMB18E2 或 RAMB36E2 等存储块时，除容量还要满足合法的端口位宽和读写方式。总位数相同的两个数组也可能需要不同的块数。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@map_mem [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 打印映射统计 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1129) · [`Sn_CommandMapMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1733)

处理函数中出现的符号 · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1746) · [`Sn_CommandMapTech`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1748)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
