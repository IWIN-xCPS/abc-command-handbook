# `andpos`

[简体中文](../../zh/commands/andpos.md)

Conjoin the primary outputs of a combinational AIG. A subsequent SAT query requires all original outputs to hold together.

![Outputs p and q → Conjoin targets → p ∧ q](../figures/andpos.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
andpos
print_stats
```

Example output

```text
pilot                         : i/o =   10/    1  lat =    0  and =     22  lev =  9
```

## How it works

Combining three outputs takes two binary ANDs here. The `and` count rises from 20 to 22 and `lev` from 7 to 9.

A typical combinational miter compares paired outputs and ORs their differences. Any assignment activating that signal distinguishes the two designs.

## Options

```text
andpos [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | **No effect.** Does not change how combinational logic is handled. | — |
| `-h` | print the command usage | — |

## Pitfalls

Check name and position matching. Implication rules out differences in only one direction. Equivalence requires both.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L115) · [`Abc_CommandAndPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L509)

Symbols in the handler · [`Abc_NtkCombinePos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L554)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
