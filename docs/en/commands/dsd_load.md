# `dsd_load`

[简体中文](../../zh/commands/dsd_load.md)

Restore a DSD manager from a file for structural matching or filtering.

![Open DSD file → Clear selected manager → Restore if format is valid](../figures/dsd_load.svg)

## When to use

Select the second manager with `-b`.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load cells.dsd
```

## How it works

After opening the file the command clears the selected manager before validating its format. Save a backup with `dsd_save` before switching libraries in case the format is incompatible.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_load [-bh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggles processing second manager | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L151) · [`Abc_CommandDsdLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3558)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3595) · [`If_DsdManLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3604)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
