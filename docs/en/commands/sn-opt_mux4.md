# `@opt_mux4`

[简体中文](../../zh/commands/sn-opt_mux4.md)

Balance mux trees and compress triplets for four-input LUTs before mapping selection logic.

![Mux tree → Balance and group triples → Logic for 4-input LUTs](../figures/sn-opt_mux4.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@opt_mux4 -n
```

## How it works

The `-L 0` setting chooses thresholds of eight MUXes for buses and 32 for scalars. Check the reported `estimated LUT4 saving` against an actual mapping run.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@opt_mux4 [-M module] [-L num] [-anvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M name` | select module and reachable hierarchy | current top |
| `-L num` | minimum priority-chain mux count; 0 chooses 8 for buses, 32 for scalars | 0 |
| `-a` | toggle area-only compression without depth guard | no |
| `-n` | toggle preview without changing SN or GIA | no |
| `-v` | toggle per-module rewrite counts | no |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1127) · [`Sn_CommandOptMux4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1446)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1470) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1471) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1474) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1477) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1486)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
