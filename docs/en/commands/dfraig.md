# `dfraig`

[简体中文](../../zh/commands/dfraig.md)

Perform functional reduction with DAR on an ordinary AIG. Retain equivalent alternatives or explicitly opt into speculative reduction.

![AIG nodes → DAR functional reduction → Keep choices with -c · With -c, a proven match can remain available as an alternative implementation for mapping.](../figures/dfraig.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
dfraig
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

`-c` keeps equivalent implementations for mapping and `-r` enables speculative reduction. After speculation, check equivalence independently before continuing synthesis.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
dfraig [-C num] [-sprcvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | limit on the number of conflicts | 100 |
| `-s` | toggle considering sparse functions | yes |
| `-p` | toggle proving the miter outputs | no |
| `-r` | toggle speculative reduction | no |
| `-c` | toggle accumulation of choices | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L103) · [`Abc_CommandDFraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L623)

Symbols in the handler · [`Abc_NtkDarFraig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L628)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
