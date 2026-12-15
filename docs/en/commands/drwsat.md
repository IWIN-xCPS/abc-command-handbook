# `drwsat`

[简体中文](../../zh/commands/drwsat.md)

Optimize a hashed network with DAR before SAT solving. Optional balancing changes the graph and a separate solver call tests it.

![Hashed miter → DAR rewrites → Ready for a separate SAT run](../figures/drwsat.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
drwsat
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

The example retains 20 ANDs at 7 levels. For a miter, follow with `sat` to test whether an assignment can assert the difference output.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
drwsat [-bvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-b` | toggle internal balancing | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L119) · [`Abc_CommandDrwsat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1778)

Symbols in the handler · [`Abc_NtkDrwsat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1783)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
