# `cretime`

[简体中文](../../zh/commands/cretime.md)

Use equivalence classes for forward retiming of a sequential logic network and inspect how far register boundaries can move.

![Register equivalence classes → Move forward across fanout → May need more registers](../figures/cretime.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

```abc
read examples/flows/safe.blif
cretime
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    3  nd =     4  edge =      7  cube =     4  lev = 2
```

## How it works

The register count rises from two to three here. Moving a register forward across a branch can require state storage on multiple branches.

Retiming moves registers across logic to redistribute depth among stages. Feedback loops and initial-state constraints limit legal moves.

## Options

```text
cretime [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Compare both register count and longest path. Use sequential verification when state encoding changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L115) · [`Abc_CommandCRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1626)

Symbols in the handler · [`Abc_NtkCRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1631)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [Glossary](../glossary.md)
