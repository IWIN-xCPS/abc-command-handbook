# `undc`

[简体中文](../../zh/commands/undc.md)

Represent unspecified register initial values with free inputs so verification can choose them explicitly.

![Two unknown initial bits → Two free inputs at reset → Share one control register · Each free input chooses one unknown bit at startup. The shared control switches both paths back to normal updates afterward.](../figures/undc.svg)

## When to use

Before running the example · [`read`](read.md) → [`init`](init.md)

## Quick start

```abc
read examples/flows/bug.blif
init -d
undc
print_stats
```

Example output

```text
The number of converted latches with DC values = 2.
pipeline                      : i/o =    3/    1  lat =    3  nd =     6  edge =     10  cube =     7  lev = 2
```

## How it works

The two unknown initial bits each get a fresh input and share one control register. That register selects the external values only in the first frame, giving three inputs and three registers.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
undc [-ch]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggles transforming CEX after "logic;undc;st;zero" | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L109) · [`Abc_CommandUndc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L813)

Symbols in the handler · [`Abc_NtkCollectLatchValuesStr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L849) · [`Abc_CexTransformUndc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L860) · [`Abc_CexFree`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L863) · [`Abc_NtkConvertDcLatches`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L881)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`init`](init.md) · [Glossary](../glossary.md)
