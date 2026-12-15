# `cexload`

[简体中文](../../zh/commands/cexload.md)

Copy the stored counterexample into the active slot to revisit an earlier trace.

![Saved failure at t = 2 → Copy into the current slot → Replay with testcex · The saved copy survives the load. Replay assumes compatible registers and input order.](../figures/cexload.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md) → [`cexsave`](cexsave.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 3
cexsave
cexload
```

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.01 sec
```

## How it works

Loading copies the stored trace, so it can be loaded again. Recheck witness input order after switching interfaces.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
cexload [-h]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L99) · [`Abc_CommandCexLoad`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L886)

Symbols in the handler · [`Abc_CexDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSim.c#L906)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [`cexsave`](cexsave.md) · [Glossary](../glossary.md)
