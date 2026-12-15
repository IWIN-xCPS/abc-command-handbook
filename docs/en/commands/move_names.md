# `move_names`

[简体中文](../../zh/commands/move_names.md)

Transfer input, output and latch names from another network. Matching counts permit pairing, but verify bit order too.

![Reference port names → Pair interfaces in order → Renamed ports and latches](../figures/move_names.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/lab/and2.blif
strash
move_names examples/flows/and.blif
print_stats
```

Example output

```text
and2                          : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## How it works

The network still appears as `and2` after transfer. Use `print_io` to inspect port names because the network title alone cannot show pin renaming.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
move_names [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | print the command usage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L136) · [`Abc_CommandMoveNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2243)

Symbols in the handler · [`Abc_NtkMoveNames`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2245) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2272)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
