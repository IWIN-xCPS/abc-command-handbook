# `@blast`

[English](../../en/commands/sn-blast.md)

把层次 SN 设计的选定模块展开成扁平 GIA。需要将优化结果送回设计时，先用 `@status` 检查提取边界。

![选定的 SN 模块 → 按边界提取 → 扁平 GIA](../figures/sn-blast.svg)

## 何时用

示例准备步骤 · [`@read`](sn-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
@read design.sn
@blast -c
@status
```

## 工作原理

后续准备回填时用 `-c`，将状态边界留在 SN 中，只提取组合逻辑。`-q` 生成用于证明的状态动作和触发条件，结果不能用 `@put` 回填。

层次化 HDL 前端先解析模块、实例和参数，再按指定顶层构建设计。实例路径能区分同一模块的不同副本。

## 参数

```text
@blast [-M module] [-ctdbrpfaqNuzvh] [-R pin=0,pin=1] [-E reset|asserted]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M name` | 选择之后由 @put 替换的模块 | current top |
| `-A mem or mul` | 源码 · 切出存储器或乘法器，启用验证模式 | — |
| `-B name` | 源码 · 指定模块名 | — |
| `-I path` | 源码 · 指定实例路径 | — |
| `-V` | 为验证提取并保留原始状态极性（-A、-B 或 -I 隐含启用） | — |
| `-R list` | 将标量输入固定为常量，未指定 -E asserted 时异步控制无效 | — |
| `-E mode` | 与 -q 配合，选择互补的复位动作或复位有效时的证明视图 | — |
| `-N` | 与 -a 配合，按实例和寄存器标识配对状态，不依赖索引 | — |
| `-a` | 执行经检查的闭合单时钟分析，拒绝不支持的切口和时钟域 | — |
| `-q` | 生成带名称的状态动作及触发条件证明签名，包括普通锁存器 | — |
| `-z` | 与 -a 配合，显式假设未指定的状态为零（仅供分析） | — |
| `-u` | 与 -a 或 -q 配合，允许指定不透明宏单元切口，模型显式依赖这些条件 | — |
| `-c` | 使用组合 AIG 模式 | — |
| `-t` | 普通模式提取采样状态转移关系，与 -a 配合时提取经检查的自由状态关系 | — |
| `-d` | 切换面向延迟优化的比较器位展开 | enabled |
| `-b` | 切换按到达时间驱动的 Booth 乘法器位展开 | Baugh-Wooley |
| `-r` | 切换串行进位加法器 | Brent-Kung; profile-driven for multipliers |
| `-p` | 为验证展开已映射的存储、DSP 和进位原语 | — |
| `-f` | 保留 Liberty 触发器单元作为不透明边界（允许映射后执行 @put） | — |
| `-v` | 打印位展开统计，分析模式还会显示逐位标识与极性 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对顶层、宏定义和文件次序。前端功能受构建选项和可用依赖影响。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1137) · [`Sn_CommandBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2370)

处理函数中出现的符号 · [`Sn_CommandBlastCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2478) · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2491) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2493) · [`Sn_CommandClockBlast`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2509) · [`Sn_DesignToGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L2512)

[`@read`](sn-read.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
