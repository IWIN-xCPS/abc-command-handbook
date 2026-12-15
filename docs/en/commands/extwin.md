# `extwin`

[简体中文](../../zh/commands/extwin.md)

Extract a local window around an object ID and radius in a sequential AIG for separate optimization or verification.

![Sequential AIG → Pick object ID and radius → Extract a local window](../figures/extwin.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
extwin -N 4 -D 2
print_stats
```

Example output

```text
interlock                     : i/o =    2/    3  lat =    2  and =      1  lev =  1
```

## How it works

The `-N` option uses internal graph object IDs. Structural hashing may renumber them, so locate the center in the current graph.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
extwin [-ND <num>] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N num` | the ID of the object to use as the center | -1 |
| `-D num` | the "radius" of the window | 5 |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L126) · [`Abc_CommandExtWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3262)

Symbols in the handler · [`Abc_NtkDarExtWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L3270)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
