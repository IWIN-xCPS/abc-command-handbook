# `iresyn`

[简体中文](../../zh/commands/iresyn.md)

Run Ivy combinational resynthesis on a hashed network. Toggle level preservation and compare size with depth.

![Hashed AIG → Ivy resynthesis → Compare ANDs and levels](../figures/iresyn.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
iresyn
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  4
```

## How it works

Here depth drops from 7 to 4 levels with 20 ANDs retained. Compare the 7 levels after one `irw` from the same input to see the effect of the longer resynthesis flow.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
iresyn [-lvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-l` | toggle preserving the number of levels | yes |
| `-z` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L120) · [`Abc_CommandIResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1846)

Symbols in the handler · [`Abc_NtkIvyResyn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1850)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
