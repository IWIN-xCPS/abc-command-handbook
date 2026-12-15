# `write_json`

[简体中文](../../zh/commands/write_json.md)

Serialize the JSON objects stored by read_json. Use a netlist writer for the ordinary logic network.

![Session JSON objects → Serialize stored data → JSON document](../figures/write_json.svg)

## When to use

Before running the example · [`read_json`](read_json.md)

## Quick start

```abc
read_json examples/lab/tree.json
write_json copy.json
```

Output files · `copy.json`

## How it works

The previously parsed tree is saved as `copy.json`. Check object fields and array order.

Structured exchange relies on field names, identifiers and nesting. A syntactically valid file must also match the reader’s schema.

## Options

```text
write_json [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | output extracted version | — |
| `-h` | print the help message | — |

## Pitfalls

Check writer version and field types, especially the correspondence between names and IDs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L179) · [`IoCommandWriteJson`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4439)

Symbols in the handler · [`Json_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4441) · [`Json_Extract`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4442)

[`read`](read.md) · [`print_io`](print_io.md) · [`read_json`](read_json.md) · [Glossary](../glossary.md)
