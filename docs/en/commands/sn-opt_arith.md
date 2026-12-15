# `@opt_arith`

[简体中文](../../zh/commands/sn-opt_arith.md)

Fuse carry inputs and compress word-level add/subtract trees. Preview candidates with `-n` without changing the design or GIA.

![Add/subtract tree → Fuse carry inputs → Compressed tree](../figures/sn-opt_arith.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@opt_arith -n -v
```

## How it works

For `a + b + cin`, feeding the one-bit `cin` to the carry input can avoid a separate word-wide addition. The report counts carry fusions and carry-save adder trees separately.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@opt_arith [-M module] [-nvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | select module and reachable hierarchy | current top |
| `-n` | toggle preview without changing SN or GIA | no |
| `-v` | toggle per-module rewrite counts | no |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1126) · [`Sn_CommandOptArith`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1393)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1408) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1409) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1412) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1415) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1422)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
