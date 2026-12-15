# `rd_inv`

[简体中文](../../zh/commands/rd_inv.md)

Redistribute inversions using polarity relationships of self-dual and self-anti-dual functions in an AIG. Recheck combinational equivalence afterward.

![Self-dual f → Invert all inputs → f(¬x) = ¬f(x)](../figures/rd_inv.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
rd_inv
print_stats
```

Example output

```text
The number of nodes on the critical paths =      7  (35.00 %)
Total 2 self-anti-dual functions, Critical(0.000000), Non-critical(1.000000) / 1 self-dual are modified, Critical(0.000000), Non-critical(1.000000). Total process rate 0.100000
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

A self-dual function obeys `f(¬x) = ¬f(x)` where `¬x` complements all inputs together. This identity lets an output inversion move to the input side.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
rd_inv
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | verbose output | — |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L111) · [`Abc_CommandRmInverter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L494)

Symbols in the handler · [`Abc_NtkRmInverter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L523)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
