# `senseinput`

[简体中文](../../zh/commands/senseinput.md)

Check how outputs respond to input changes under a constraint. Supply a combinational AIG with at least two outputs.

![Constrained AIG → Change an input → Observe output sensitivity](../figures/senseinput.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
senseinput
```

Example output

```text
The outputs are sensitive to 7 (out of 10) inputs:
0 1 4 5 6 7 9
```

## How it works

ABC fixes one input to 0 and 1 in turn and compares the other outputs, using the last output as a constraint. The seven indices are candidates because unresolved inputs also make the list.

Fanin traversal finds structural support. A variable affects the function only if its two cofactors differ on some assignment.

## Options

```text
senseinput [-C num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the max number of conflicts at a node | 1000 |
| `-v` | toggle printing verbose information | yes |
| `-h` | print the command usage | — |

## Pitfalls

Restructuring can change the reachable nodes. Check input order before interpreting support indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L146) · [`Abc_CommandSenseInput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3260)

Symbols in the handler · [`Abc_NtkSensitivity`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3266) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3300)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
