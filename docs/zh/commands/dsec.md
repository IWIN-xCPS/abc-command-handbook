# `dsec`

[English](../../en/commands/dsec.md)

比较两个带寄存器的电路，检查它们从各自初态接收相同输入序列时，输出是否逐拍一致。

![共用输入序列 → 跟踪成对的状态 → 寻找输出不一致的时刻 · 两侧的状态编码可以不同。即使此前每拍输出都相同，只要存在一次可达的输出差异，就足以否定等价。](../figures/dsec.svg)

## 何时用

时序优化或寄存器重定时后，内部状态的对应关系可能改变。用 `dsec` 检查可观察行为。组合逻辑比较用 [`cec`](cec.md)，单个电路的安全性质可用 [`pdr`](pdr.md)。

## 快速上手

```abc
read examples/flows/safe.blif
strash
write_aiger -s design.aig
dsec examples/flows/safe.blif design.aig
```

先以 [`write_aiger`](write_aiger.md) 保存带名称的时序 AIG，再比较原 BLIF 与导出文件。此例得到 `Networks are equivalent.`。

```abc
dsec -F 4 examples/flows/safe.blif examples/flows/bug.blif
```

两边都有 `en` 和 `bad`，但程序报告 `NOT EQUIVALENT after simulation`。连续两拍令 `en=1`，互锁电路的状态是 `00 → 10 → 10`，流水线是 `00 → 10 → 11`。第 2 帧两边的 `bad` 分别为 0 和 1。

## 工作原理

### 比较可达的状态对

ABC 建立时序 [`miter`](miter.md)。左右电路共享外部输入，各自推进内部状态。只要一对输出在某一拍不相等，差异输出就为 1。任意一条这样的轨迹就足以否定等价性。

若结构哈希不能直接判定，`Fra_FraigSec` 会尝试仿真、寄存器对应关系分析和逻辑化简。归纳检查需要先确认初始若干拍满足候选关系，再证明该关系能从连续若干拍延续到下一拍。主循环按 `1,2,4,…` 增加归纳深度。

## 参数

`dsec [-F num] [-T num] [-armfncvwh] [file1 [file2]]`。布尔开关每出现一次就翻转一次。

| 参数 | 默认值 | 作用 |
| --- | --- | --- |
| `file1 file2` | 自动 | 无文件时比较当前网络与规格文件。给一个时比较当前网络与该文件，给两个时比较两个文件。 |
| `-F` | 4 | 归纳深度上限。 |
| `-T` | 0 | 近似总时间上限，单位秒。0 不限。 |
| `-a` | 关 | 启用相位抽象。 |
| `-r` | 开 | 开始时做前向重定时。 |
| `-m` | 开 | 尝试通过重定时减少寄存器。 |
| `-f` | 开 | 内部使用 FRAIG 合并已证明等价的节点。 |
| `-n` | 关 | 忽略名称，按位置对齐。 |
| `-c` | 开 | 读取时检查网表。 |
| `-v` | 关 | 显示各阶段进度。 |
| `-w` | 关 | 显示额外的统计信息。 |
| `-h` | — | 打印用法。 |

## 易错点

- 两个输入都需要寄存器。先核实初态、输入配对和输出延迟。相差一拍的输出会被判为不同。
- `-F 4` 限制归纳深度。仿真可能检查更长的序列。看到未决时，不能把已尝试的深度当成等价保证。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L109) · `abcVerify.c`
- [选项与时序前置条件](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L397-L524) · `abcVerify.c`
- [操作数来源](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L1532-L1622) · `abcUtil.c`
- [构造时序 miter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L3183-L3255) · `abcDar.c`
- [默认值](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraSec.c#L52-L83) · `fraSec.c`
- [预处理和仿真](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraSec.c#L118-L251) · `fraSec.c`
- [重定时和递增归纳深度](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fra/fraSec.c#L325-L489) · `fraSec.c`
