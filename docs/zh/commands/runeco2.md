# `runeco2`

[English](../../en/commands/runeco2.md)

生成并形式验证组合 ECO 补丁。

![实现与规格 → 构造组合逻辑补丁 → 验证修补后的逻辑](../figures/runeco2.svg)

## 何时用

可分别指定补丁模块和修正后实现的输出路径。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
runeco2 -T 30 -p patch.v -o repaired.v impl.v spec.v
```

## 工作原理

省略权重文件时，程序允许使用全部网络信号，并赋予相同代价。若补丁只能接到主输入，可加 `-i` 收窄可选范围。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
runeco2 [-T num] [-S num] [-R num] [-p file] [-o file] [-imvh] <implementation> <specification> [weights]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | 帮助记录 · 时间上限，以秒计（0 表示不限） | 0 |
| `-S <num>` | 帮助记录 · 可复现采样的随机种子 | 1 |
| `-R <num>` | 帮助记录 · 目标顺序与采样的尝试次数上限 | 1 |
| `-p <file>` | 帮助记录 · 补丁模块 | patch.v |
| `-o <file>` | 帮助记录 · 修正后的实现 | out.v |
| `-i` | 帮助记录 · 切换仅从主输入取信号 | 否 |
| `-m` | 帮助记录 · 切换始终使用补丁模块实例 | 否 |
| `-v` | 帮助记录 · 切换打印细化详情 | 否 |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L101) · [`Acb_CommandRunEco2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/acb/acbEco2.cpp#L2176)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
