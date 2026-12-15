# `enlarge`

[简体中文](../../zh/commands/enlarge.md)

Enlarge a verification target with states that can reach it within several steps, changing the starting set for reachability analysis.

![Original target set → Add bounded predecessors → Expanded reachability target](../figures/enlarge.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
enlarge -F 2
print_stats
```

Example output

```text
interlock                     : i/o =    2/    1  lat =    2  and =      3  lev =  2
```

## How it works

The example changes `i/o` to `2/1` while retaining two registers. The additional input supplies an independent value for an unrolled step.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
enlarge [-F <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | the number of timeframes to unroll (&lt;num> > 0) | 5 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L84) · [`Abc_CommandEnlarge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L199)

Symbols in the handler · [`Abc_NtkDarEnlarge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L205)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
