# `read_json`

[简体中文](../../zh/commands/read_json.md)

Parse JSON objects and strings into session storage for write_json. The objects do not automatically become the current logic network.

![JSON document → Parse objects and strings → Session object store](../figures/read_json.svg)

## When to use

Import data exported by another tool in a supported JSON format.

## Quick start

```abc
read_json examples/lab/tree.json
write_json tree.json
```

Output files · `tree.json`

## How it works

The example writes the parsed data back to `tree.json`. Compare parsed fields since whitespace may change.

Structured exchange relies on field names, identifiers and nesting. A syntactically valid file must also match the reader’s schema.

## Options

```text
read_json [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Check writer version and field types, especially the correspondence between names and IDs.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L142) · [`IoCommandReadJson`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1830)

Symbols in the handler · [`Json_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1832)

[`read`](read.md) · [`print_io`](print_io.md) · [Glossary](../glossary.md)
