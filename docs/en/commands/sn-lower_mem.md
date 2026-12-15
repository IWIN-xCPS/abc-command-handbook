# `@lower_mem`

[简体中文](../../zh/commands/sn-lower_mem.md)

Lower selected small arrays to registers and read multiplexers. Out-of-range reads return zero and out-of-range writes are ignored.

![Small array → Split storage and reads → Registers + read mux](../figures/sn-lower_mem.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@lower_mem -S 64
```

## How it works

The `-S 64` limit applies to width times depth per array. Eight 8-bit entries qualify and sixteen exceed the limit, with `-I` adding a path constraint when present.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@lower_mem [-M module] [-I path]... [-S max_bits] [-acnh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M <str>` | selected module and hierarchy | current top |
| `-S <num>` | width times depth limit per array; intersects path selection | — |
| `-I <str>` | memory path or instance subtree, relative to selected root | — |
| `-a` | explicitly select all native memories | — |
| `-c` | toggle disjoint constant writers on one clock | no |
| `-n` | preview expansion and unsupported memories | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1130) · [`Sn_CommandLowerMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1618)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1650) · [`Sn_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1651) · [`Sn_ManDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1680) · [`Sn_ManAdvanceRevision`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1705) · [`Sn_AbcUpdateMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1706)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
