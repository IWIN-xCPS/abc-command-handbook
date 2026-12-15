# `dretime`

[简体中文](../../zh/commands/dretime.md)

Move register boundaries in a sequential AIG to reduce register count or push registers forward. Check initial behavior afterward.

![Sequential AIG → Move state boundaries → Recheck initial behavior](../figures/dretime.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `dret`

## Quick start

```abc
read examples/flows/safe.blif
strash
dretime
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## How it works

This run ends with two registers and three ANDs. Compare the logic driving individual registers to tell whether boundaries moved.

Retiming moves registers across logic to redistribute depth among stages. Feedback loops and initial-state constraints limit legal moves.

## Options

```text
dretime [-NS num] [-mfbiavh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the max number of one-frame iterations to perform | 20 |
| `-S num` | the max number of forward retiming steps to perform | 100000 |
| `-m` | toggle min-area retiming and most-forward retiming | min-area |
| `-f` | enables forward-only retiming | no |
| `-b` | enables backward-only retiming | no |
| `-i` | enables init state computation | yes |
| `-a` | enables a fast most-forward algorithm | no |
| `-v` | enables verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Compare both register count and longest path. Use sequential verification when state encoding changes.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L113) · [`Abc_CommandDRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1337)

Symbols in the handler · [`Abc_NtkDarRetime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1348) · [`Abc_NtkDarRetimeF`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1349) · [`Abc_NtkDarRetimeMinArea`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1350) · [`Abc_NtkDarRetimeMostFwd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1351)

[`retime`](retime.md) · [`dsec`](dsec.md) · [`print_level`](print_level.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
