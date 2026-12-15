# `&decpla`

[English](../../en/commands/gia-decpla.md)

对明确标注 `.type fr` 的 PLA 进行分解和校验。

![含 .type fr 的 PLA → 分解开集与关集 → 校验分解结果](../figures/gia-decpla.svg)

## 何时用

多次尝试优先选 AND 最少的结果，平局看层级。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&decpla -K 2 explicit-fr.pla
```

## 工作原理

`-O 1` 先单独综合各输出，再按 AND 数从小到大处理。这个顺序影响后续输出能复用的逻辑，最终输出引脚仍按文件顺序排列。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
&decpla [-KOSQCN num] [-o file] [-pcmbrwxh] <file> [file2]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-p` | 仅校验 PLA 并打印统计，保持当前 AIG 不变 | — |
| `-m` | 通过加权分离最小化各输出的支撑 | — |
| `-b` | 按输入顺序删除变量以最小化支撑（与 -S 不兼容） | — |
| `-S num` | 支撑选择与分组使用的无符号种子 | 0 |
| `-Q num` | 输出排序使用的独立种子（需指定 -O 3） | — |
| `-o file` | 保留原接口，将 FR 型 PLA 写入新文件 | — |
| `-C num` | 最终验证中每次 SAT 查询的冲突次数上限 | 10000 |
| `-N num` | 已采纳的 AND 数量上限，不计试探性节点 | 200000 |
| `-K num` | 使用连续种子尝试分解的次数 | 1 |
| `-O num` | 输出的综合顺序 | 0 |
| `-r` | 禁用已完成函数的复用 | — |
| `-c` | 按端口位置将 & 工作区的当前组合 AIG 与 PLA 做等价检查 | — |
| `-w` | 切换是否使用弱 AND/OR 分解 | 是 |
| `-x` | 切换是否使用异或分解 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L157) · [`Decpla_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L27)

处理函数中出现的符号 · [`Decpla_OptionsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L35) · [`Decpla_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L80) · [`Decpla_SupportSize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L82) · [`Decpla_Verify`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L86) · [`Decpla_Decompose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/decpla/decplaCom.c#L97)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
