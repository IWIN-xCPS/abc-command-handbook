# `irws`

[简体中文](../../zh/commands/irws.md)

Use Ivy sequential AIG rewriting to seek replacements in register-related logic. Follow with a sequential equivalence check.

![Register-related logic → Ivy sequential rewriting → Check with SEC afterward](../figures/irws.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
irws
print_stats
```

Example output

```text
pipeline                      : i/o =    1/    1  lat =    2  and =      1  lev =  1
```

## How it works

The example’s `lat = 2` measures state storage and `and = 1` measures combinational logic. Even if both counts stay unchanged, compare output traces under identical initialization and inputs.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
irws [-zvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | Source · Toggle level updates | — |
| `-z` | toggle using zero-cost replacements | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L105) · [`Abc_CommandIRewriteSeq`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L510)

Symbols in the handler · [`Abc_NtkIvyRewriteSeq`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L514)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
