# `fold`

[简体中文](../../zh/commands/fold.md)

Fold separate constraints into a sequential property so later checks can analyze bad outputs on admissible traces.

![Three outputs → Fold in one constraint → Two constrained targets](../figures/fold.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`addflop`](addflop.md) → [`constr`](constr.md)

## Quick start

```abc
read examples/pilot.blif
strash
addflop
constr -N 1
fold
print_stats
```

Example output

```text
Setting the last 1 POs as constraint outputs.
pilot                         : i/o =   10/    2  lat =    1  and =     23  lev =  8
```

## How it works

The example tags the last output and folds it in, reducing three outputs to two. The remaining target logic incorporates the constraint.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
fold [-cvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle complementing constraints while folding | no |
| `-v` | toggle printing verbose information | no |
| `-s` | toggle performing sequential cleanup | yes |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L88) · [`Abc_CommandFold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L794)

Symbols in the handler · [`Abc_NtkDarFold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L801) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L837)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`addflop`](addflop.md) · [`constr`](constr.md) · [Glossary](../glossary.md)
