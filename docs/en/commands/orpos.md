# `orpos`

[简体中文](../../zh/commands/orpos.md)

Combine outputs into one disjunctive target. Any asserted original output activates it.

![Outputs p and q → Accept either target → p ∨ q](../figures/orpos.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
orpos
print_stats
```

Example output

```text
pilot                         : i/o =   10/    1  lat =    0  and =     22  lev =  9
```

## How it works

The example reduces three outputs to one and adds two ANDs. De Morgan’s law lets an AIG implement OR with ANDs and complemented edges.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
orpos [-rxh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-r` | performs the reverse transform (OR decomposition) | no |
| `-x` | toggles combining the PO using XOR | no |
| `-h` | print the command usage | — |

## Pitfalls

Combining outputs leaves one output. The parser rejects `-c`. Use `-x` for an exclusive OR.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L114) · [`Abc_CommandOrPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L415)

Symbols in the handler · [`Abc_NtkCombinePos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L422) · [`Abc_NtkToDarBmc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L457) · [`Abc_NtkFromAigPhase`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L459) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L460)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
