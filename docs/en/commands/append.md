# `append`

[简体中文](../../zh/commands/append.md)

Append combinational logic to the current AIG, reusing named inputs and adding outputs so both sets of functions can be observed.

![pilot has three outputs → Reuse a, b and their AND → Add one observable output · The appended design computes a ∧ b. The current graph already contains that node, so only the output count increases.](../figures/append.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
append examples/flows/and.blif
print_stats
```

Example output

```text
Networks have different number of primary inputs.
Abc_NtkAppend(): The union of the network PIs is computed (warning).
pilot                         : i/o =   10/    4  lat =    0  and =     20  lev =  7
```

## How it works

The example reports an input union. The graph already contains `a,b` and `a ∧ b`, so the output count reaches four while inputs stay at ten and ANDs at twenty.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
append [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | **No effect.** Does not change how combinational logic is handled. | — |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L121) · [`Abc_CommandAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L951)

Symbols in the handler · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L988) · [`Abc_NtkAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1001) · [`Abc_AigCleanup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1009)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
