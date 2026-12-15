# `dsd_ps`

[简体中文](../../zh/commands/dsd_ps.md)

Inspect DSD manager statistics and select structures by occurrence count or support size.

![Stored DSD records → Count prime nodes → Count structures using them](../figures/dsd_ps.svg)

## When to use

Before running the example · [`dsd_load`](dsd_load.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load cells.dsd
dsd_ps
```

## How it works

`ObjNDSD` counts prime nodes that admit no further disjoint-support decomposition. `StrNDSD` counts structures containing at least one such node, possibly several.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_ps [-NS num] [-obvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | show structures whose ID divides by N | 0 |
| `-S num` | show structures whose support size is S | 0 |
| `-o` | toggles printing occurrence distribution | no |
| `-t` | toggles dumping truth tables | no |
| `-b` | toggles processing second manager | no |
| `-v` | toggles verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L153) · [`Abc_CommandDsdPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3695)

Symbols in the handler · [`If_DsdManPrint`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3750)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [Glossary](../glossary.md)
