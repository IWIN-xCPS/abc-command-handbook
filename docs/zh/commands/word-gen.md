# `%gen`

[English](../../en/commands/word-gen.md)

用紧凑的 mini-Verilog 字符串生成测试设计。

![迷你 Verilog 字符串 → 解析表达式 → 测试设计](../figures/word-gen.svg)

## 何时用

复杂表达式可先用 -F 写到文件，再交给完整的 Verilog 前端。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%gen "mtest;i4a,b;o4z=a*b"
```

## 工作原理

输入字符串先交给字级 Verilog 读取器。对生成结果运行 `%ps` 可核对端口和运算类型。

字级电路把加法、比较等运算连同位宽保留为节点。位展开后，每个字会对应一组布尔信号。

## 参数

```text
%gen [-F file] [-svh] "<mini_verilog_string>"
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F file` | 可选的标准 Verilog 输出文件名 | unused |
| `-s` | 用精简格式打印 Verilog | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对符号扩展、截断和位序。普通网络统计无法直接显示独立字级对象的变化。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L83) · [`Abc_CommandGenWlc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L322)

处理函数中出现的符号 · [`Wlc_ReadVer`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L379) · [`Wlc_AbcUpdateNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L381)

[`%read`](word-read.md) · [`%ps`](word-ps.md) · [`&ps`](gia-ps.md) · [术语表](../glossary.md)
