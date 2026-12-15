# `swappos`

[简体中文](../../zh/commands/swappos.md)

Swap the drivers of output 0 and an indexed output to put the target of interest first.

![Outputs 0 and i → Exchange drivers → Target i now drives 0](../figures/swappos.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
swappos -N 2
print_io
```

Example output

```text
Primary inputs (10):  0=a 1=b 2=c 3=d 4=e 5=f 6=g 7=h 8=k 9=sel
Primary outputs (3): 0=match 1=mux 2=parity
Latches (0):
```

## How it works

The command swaps drivers and keeps port names in place. The list still reads `match`, `mux`, `parity`, although the first port now computes parity.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
swappos [-N <num>] [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the zero-based index of the PO to swap | -1 |
| `-h` | print the command usage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L117) · [`Abc_CommandSwapPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L668)

Symbols in the handler · [`Abc_NtkSwapOneOutput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L672) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L719)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
