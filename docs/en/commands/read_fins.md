# `read_fins`

[简体中文](../../zh/commands/read_fins.md)

Load a fault list for the current network. ABC matches each fault to an input or internal node by name.

![Fault list → Match signals by name → Store ID and fault type · The fault record 1 a SA0 models input a stuck at 0.](../figures/read_fins.svg)

## When to use

Before running the example · [`read`](read.md)

## Quick start

Create `faults.txt` in the working directory with these two lines.

```text
1 a SA0
2 b SA1
```

Read the design and the fault list in ABC.

```text
read examples/pilot.blif
read_fins faults.txt
```

Look for `Finished reading 2 lines`. For a mapped network, [`faultclasses -g`](faultclasses.md) can generate a matching list.

## How it works

Each line gives a consecutive number starting at 1, an object name and a fault type. `SA0` and `SA1` mean stuck at 0 and stuck at 1. ABC resolves the name to an object ID and stores the ID and fault type together in `vFins`.

## Options

```text
read_fins [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | enable verbose output | no |
| `-h` | prints the command summary | — |

## Pitfalls

ABC discards the old list before reading the new one. Check the object names against the current network and verify the reported line count.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L133) · [`IoCommandReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1217) · [`Io_ReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDetect.c#L164)

Symbols in the handler · [`Io_ReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1219)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [Glossary](../glossary.md)
