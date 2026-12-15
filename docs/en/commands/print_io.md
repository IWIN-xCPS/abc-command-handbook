# `print_io`

[简体中文](../../zh/commands/print_io.md)

List the current network’s ports in order or inspect the immediate neighbors of one named node.

![Inputs a and b → Node ab → Consumers abc, x, y · On pilot.blif, print_io ab lists three consumers despite the Fanouts (2) heading. Count the names in this example.](../figures/print_io.svg)

## When to use

When [`cec`](cec.md) cannot match ports, check input and output names on each side. Supply a node name to trace a signal one step at a time.

With `abc.rc` loaded, `pio` is short for `print_io`.

## Quick start

```abc
read examples/pilot.blif
print_io
```

Inputs run from `0=a` to `9=sel`. Outputs are `match`, `mux` and `parity` in that order. `Latches (0)` confirms the example has no latches.

```abc
read examples/pilot.blif
print_io ab
```

Inputs `a` and `b` drive `ab`. Its three immediate consumers are `abc`, `x` and `y`. This revision actually prints `Fanouts (2)`. The parenthesized count is wrong.

## How it works

With no node argument ABC lists primary inputs and primary outputs in network order, numbering each group from zero. It also lists latches and their terminal signals. For one node the printer walks direct fanins and fanouts. If it receives a primary output object it first moves to that output’s driver.

## Options

`print_io [-fh] [node]`

| Option | Initial value | Effect |
| --- | --- | --- |
| `-f` | on | Toggle latches in the full listing. Specify once to hide them. |
| `-h` | — | Print usage. |

## Pitfalls

- The `Fanouts` count reuses the fanin count. The names come from the fanout loop, so use the three names in this example.
- Internal names may disappear after [`strash`](strash.md). Query original names before restructuring.
- To inspect the interface returned from GIA, run [`&put`](gia-put.md) first.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L95) · [`Abc_CommandPrintIo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L363-L419)
- [`Abc_NtkPrintIo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L522-L546) Enumerate ports and latches in order.
- [`Abc_NodePrintFanio`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L1071-L1090) Compare the count at line 1086 with the following loop.
