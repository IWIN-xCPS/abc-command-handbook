# `write_ntk`

[简体中文](../../zh/commands/write_ntk.md)

Dump nodes and fanins in ABC's text representation to trace internal identifiers.

![Network nodes → List fanins by ID → ABC network dump](../figures/write_ntk.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/pilot.blif
strash
write_ntk nodes.txt
```

Output files · `nodes.txt`

## How it works

Direct fanins reconstruct dependencies. Align node IDs before comparing files.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
write_ntk <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-h` | print the help massage | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L166) · [`IoCommandWriteNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3593)

Symbols in the handler · [`Abc_NtkObjNumMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3619) · [`Abc_ObjForEachFanin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3634) · [`Abc_ObjFanin0`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3639)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
