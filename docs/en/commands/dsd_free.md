# `dsd_free`

[简体中文](../../zh/commands/dsd_free.md)

Release the active DSD manager. Save the accumulated structures first if they must survive the session.

![Primary and backup managers → Choose backup with -b → Release selected manager](../figures/dsd_free.svg)

## When to use

Before running the example · [`dsd_load`](dsd_load.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
dsd_load cells.dsd
dsd_free
```

## How it works

The primary and secondary managers are released separately. Pair `dsd_load -b` with `dsd_free -b`, since plain `dsd_free` operates on the primary manager.

Disjoint-support decomposition seeks subfunctions over non-overlapping input sets. A component that cannot be decomposed further may remain intact.

## Options

```text
dsd_free [-bh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggles processing second manager | no |
| `-h` | print the command usage | — |

## Pitfalls

Check support and variable order. Different structures can implement the same function.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L152) · [`Abc_CommandDsdFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3639)

[`print_dsd`](print_dsd.md) · [`read_truth`](read_truth.md) · [`strash`](strash.md) · [`dsd_load`](dsd_load.md) · [Glossary](../glossary.md)
