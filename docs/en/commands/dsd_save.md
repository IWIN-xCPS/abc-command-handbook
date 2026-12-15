# `dsd_save`

[简体中文](../../zh/commands/dsd_save.md)

Save the active DSD manager’s structures and state to a file for reuse in another session.

![Active DSD structures → Encode sizes and state → DSD file for later reuse](../figures/dsd_save.svg)

## When to use

Before running the example · [`dsd_load`](dsd_load.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load cells.dsd
dsd_save saved.dsd
```

## How it works

The header records format version, variable count and LUT size. The command opens its destination in binary write mode, so choose a fresh name to keep an older version.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_save [-bh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggles processing second manager | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L150) · [`Abc_CommandDsdSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3489)

Symbols in the handler · [`If_DsdManSave`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3525)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [Glossary](../glossary.md)
