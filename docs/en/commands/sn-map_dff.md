# `@map_dff`

[简体中文](../../zh/commands/sn-map_dff.md)

Before flip-flop binding, fold provably constant registers, merge duplicate registers and sweep unobservable logic.

![Register bank → Fold constants and copies → Sweep unobservable logic](../figures/sn-map_dff.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@map_dff -v
```

## How it works

The `constant regs` count tracks folded constants and `merged regs` tracks duplicates. Both passes start enabled, so `-c` and `-m` disable them individually for comparison.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_dff [-cmlvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle folding constant registers | yes |
| `-m` | toggle merging identical registers | yes |
| `-l` | toggle sharing identical logic | yes |
| `-v` | print optimization statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1133) · [`Sn_CommandMapDff`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1918)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1941) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1943) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1943) · [`Sn_ManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1951) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1960)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
