# `bottommost`

[简体中文](../../zh/commands/bottommost.md)

Keep levels nearest the inputs of a combinational AIG for isolated analysis. The extracted network replaces the current one.

![Start from the inputs → Keep the first two levels → Lower slice of pilot · The retained logic still has all 10 inputs. Four cut signals become outputs, so this slice exposes a different interface.](../figures/bottommost.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
bottommost -N 2
print_stats
```

Example output

```text
pilot                         : i/o =   10/    4  lat =    0  and =      7  lev =  2
```

## How it works

Keeping two levels gives seven ANDs and four outputs. Boundary signals become outputs, so their count can exceed the original three.

An AIG represents logic with two-input ANDs and complemented edges. Shared subgraphs reduce the number of nodes freed by a local replacement.

## Options

```text
bottommost [-N num] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | max number of levels | 10 |
| `-h` | print the command usage | — |

## Pitfalls

Keep the original network and compare both `and` and `lev`. Check equivalence after combinational optimization.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L132) · [`Abc_CommandBottommost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1960)

Symbols in the handler · [`Abc_NtkBottommost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L1964)

[`strash`](strash.md) · [`rewrite`](rewrite.md) · [`balance`](balance.md) · [`cec`](cec.md) · [`read`](read.md) · [Glossary](../glossary.md)
