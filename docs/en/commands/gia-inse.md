# `&inse`

[简体中文](../../zh/commands/gia-inse.md)

Experiment with register initialization classes starting from all zeros. A new run discards any previous classification.

![All-zero starting state → Classify register starts → Replace stored classes](../figures/gia-inse.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
&get
&inse -F 3 -W 1
```

Example output

```text
After 3 frames, found a sequence to produce 0 x-values (out of 2).  Total runtime =     0.00 sec
```

## How it works

The computation receives the frame count from `-F` and the simulation word count from `-W`. This version parses `-T` and `-s` but drops both before the actual computation.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
&inse [-FWT num] [-svh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes | 10 |
| `-W num` | the number of machine words | 1000 |
| `-T num` | Accept a timeout in seconds. In this revision `Gia_ManInseTest` does not pass it to the computation | 0 |
| `-s` | Toggle the ternary simulation flag. This revision does not use the flag in the backend | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L121) · [`Abc_CommandAbc9Inse`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3272)

Symbols in the handler · [`Gia_ManInseTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L3274)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
