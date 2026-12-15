# `write_smv`

[简体中文](../../zh/commands/write_smv.md)

Write the network in SMV form for model checking. Check the state boundary and output definitions before use.

![Sequential network → Encode state updates → SMV model](../figures/write_smv.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
write_smv case.smv
```

Output files · `case.smv`

## How it works

Check initial constraints and next-state assignments. Together they determine starting states and transitions.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_smv [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the help message | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L178) · [`IoCommandWriteSmv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4391)

Symbols in the handler · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4417)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
