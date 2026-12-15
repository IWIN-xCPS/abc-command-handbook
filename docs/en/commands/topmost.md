# `topmost`

[简体中文](../../zh/commands/topmost.md)

Keep levels nearest the combinational AIG outputs and expose the cut boundary as new inputs.

![Start from the outputs → Keep the last two levels → Upper slice of pilot · The three original outputs remain. Signals arriving from the removed logic become inputs to the slice.](../figures/topmost.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
topmost -N 2
print_stats
```

Example output

```text
pilot                         : i/o =    5/    3  lat =    0  and =      2  lev =  2
```

## How it works

Keeping two levels leaves five inputs. Cut signals that shared logic in the original design can now vary independently, so check local counterexamples on the full graph.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
topmost [-N num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | max number of levels | 10 |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L131) · [`Abc_CommandTopmost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1880)

Symbols in the handler · [`Abc_NtkTopmost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1884)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
