# `dsd_merge`

[简体中文](../../zh/commands/dsd_merge.md)

Merge DSD structures from another file into the current manager to filter several collections together.

![Incoming DSD file → Check LUT and variable limits → Combine structure collections](../figures/dsd_merge.svg)

## When to use

Before running the example · [`dsd_load`](dsd_load.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load base.dsd
dsd_merge extra.dsd
```

## How it works

Both managers must use the same LUT size and the incoming variable limit cannot exceed the current one. Load the larger-capacity manager first if the limits differ.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_merge [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L155) · [`Abc_CommandDsdMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3908)

Symbols in the handler · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3947) · [`If_DsdManLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3953) · [`If_DsdManMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3956) · [`If_DsdManFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3957)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [Glossary](../glossary.md)
