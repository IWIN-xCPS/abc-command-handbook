# `&int`

[English](../../en/commands/gia-int.md)

用插值构造可达状态的近似，验证单个安全性质。先把独立约束折入电路，再查看证明状态或反例。

![单个安全性质 → 用插值近似可达状态集 → 检查证明或反例](../figures/gia-int.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&int -T 2
```

输出示例

```text
IMC: Property proved.  Time =     0.01 sec
```

## 工作原理

初态必须在近似集合中，集合内每个状态的后继也要留在其中。这样的集合只要避开坏状态，就能解释本例的 `Property proved`。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
&int [-TFCB <num>] [-PmbcdiprgsaeulnqzjwoxtykKvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | 总运行时间上限，以秒计（0 表示不限） | 0 |
| `-F <num>` | 后缀最大深度（0 表示不限） | 0 |
| `-C <num>` | 每次求像、归纳或检查查询的冲突数上限（0 表示不限） | 0 |
| `-B <num>` | 存活 BDD 节点总数上限（0 表示关闭） | 0 |
| `-P` | 切换自动调度（指定引擎选项或非零的 -F、-C、-B 会关闭自动调度） | 是 |
| `-m` | 在 MiniSat 与 CaDiCaL 之间切换 | 否 |
| `-b` | 切换后向插值 | 是 |
| `-c` | 切换独立检查插值和不变式 | 否 |
| `-d` | 切换对偶 McMillan 插值 | 否 |
| `-i` | 在归纳和组合包含关系检查之间切换 | 否 |
| `-p` | 切换 CaDiCaL 的 Pudlak 插值 | 否 |
| `-r` | 切换只对上一轮并集以外的状态求像 | 否 |
| `-g` | 切换按求像深度延长后缀 | 是 |
| `-s` | 切换对插值做有界 SAT 清扫 | 否 |
| `-a` | 切换从每份 LRAT 证明中选择较小的插值 | 否 |
| `-e` | 切换组合并简化后向求像查询 | 否 |
| `-u` | 切换 CaDiCaL 默认的预处理和搜索设置 | 否 |
| `-l` | 切换使用 LIDRUP 证明的增量式 CaDiCaL | 否 |
| `-n` | 切换反例仿真 | 是 |
| `-q` | 切换基于复位的有界前缀编码 | 是 |
| `-z` | 切换有界时序等价预处理 | 是 |
| `-j` | 切换有界证明核心最小化 | 否 |
| `-w` | 切换利用不可满足核心弱化插值 | 否 |
| `-o` | 切换共享复合状态谓词 | 否 |
| `-x` | 切换状态谓词匹配和 Houdini 归纳（关闭时使用具体状态） | 是 |
| `-t` | 切换在限时自动运行的前 2/3 时段采用前向优先的尾部搜索 | 否 |
| `-y` | 切换在限时自动运行中先短暂向后探测，再执行前向优先搜索 | 是 |
| `-k` | 切换先限时向前探测，再将插值推出的子句交给 PDR2 | 否 |
| `-K` | 切换先限时向前探测，再用 PDR2 反复进行帧插值 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L144) · [`Abc_CommandAbc9Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2010)

处理函数中出现的符号 · [`Imc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2014) · [`Imc_ManCheckParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2076) · [`Imc_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2088)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
