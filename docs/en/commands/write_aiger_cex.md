# `write_aiger_cex`

[简体中文](../../zh/commands/write_aiger_cex.md)

Export a stored counterexample as an AIGER witness for replay in other verification tools.

![Stored counterexample → Encode witness trace → AIGER witness file](../figures/write_aiger_cex.svg)

## When to use

The example starts with a bounded search for a counterexample.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`bmc`](bmc.md)

## Quick start

```abc
read examples/flows/bug.blif
strash
bmc -F 4
write_aiger_cex bad.cex
```

Output files · `bad.cex`

Example output

```text
Output 0 of miter "pipeline" was asserted in frame 2. Time =     0.02 sec
```

## How it works

The frame-two failure is saved in `bad.cex`. Replay also needs the original design with matching bit order.

A counterexample records an initial state and an input sequence. Replay should activate the reported output at the indicated frame.

## Options

```text
write_aiger_cex [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help massage | — |

## Pitfalls

Restore the input and register correspondence after reordering. Trace format, bit order and frame numbering matter.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L152) · [`IoCommandWriteAigerCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2395)

Symbols in the handler · [`Io_WriteAigerCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2419)

[`write_cex`](write_cex.md) · [`read_cex`](read_cex.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [`bmc`](bmc.md) · [Glossary](../glossary.md)
