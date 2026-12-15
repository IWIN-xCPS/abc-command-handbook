# `topoexact`

[简体中文](../../zh/commands/topoexact.md)

Use the current AIG as the functional target and synthesize node functions within a fixed BLIF topology.

![Target AIG + fixed BLIF → Check matching I/O counts → Synthesize node functions](../figures/topoexact.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/lab/and2.blif
strash
topoexact topology.blif
```

## How it works

Before searching, ABC checks that the two networks have matching combinational input and output counts. It rejects any topology node with more than six inputs.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
topoexact [-TS num] [-avh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | the runtime limit in seconds | 0 |
| `-S <num>` | the random seed to randomize the SAT solver | 0 |
| `-a` | toggle using only and-gates (not xor-gates) | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L77) · [`Abc_CommandTopoExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2170)

Symbols in the handler · [`Abc_NtkTopoExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2172) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2235) · [`Abc_NtkGetFaninMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2241) · [`Abc_NtkDupDfs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L2259)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
