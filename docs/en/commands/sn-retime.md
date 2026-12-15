# `@retime`

[简体中文](../../zh/commands/sn-retime.md)

Retime registers only when clock, reset, set and enable controls match, avoiding incompatible control boundaries.

![Register boundaries → Match clock and controls → Move compatible registers](../figures/sn-retime.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@retime -L 2
```

## How it works

For a backward move, the solver finds new register values that reproduce the original initial state. The `-i` option skips initialization and can lose known initial bits, while reset values still have to satisfy the original constraints.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@retime [-M module] [-L steps] [-G percent] [-C conflicts] [-abinvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | selected module definition (default: current top); children unchanged | — |
| `-L num` | maximum nonempty guidance batches per clock/edge domain, 1..100000 (default: 1000) | — |
| `-G num` | maximum register bits as percent of input, 100..100000 (default: 0 = unlimited) | — |
| `-C num` | maximum conflicts per initial/reset SAT query (default: 0 = unlimited) | — |
| `-a` | allow both directions; cannot combine with -b | — |
| `-b` | backward only; default is forward only | — |
| `-i` | treat moved state as don't-care; skip initial-state computation | — |
| `-n` | preview only; leave SN and GIA unchanged | — |
| `-v` | print detailed WLN guidance | — |
| `-h` | print usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1128) · [`Sn_CommandRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1304)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1336) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1337) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1346) · [`Sn_DesignRetimeWithLimits`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1348) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1350)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
