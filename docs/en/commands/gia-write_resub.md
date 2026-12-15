# `&write_resub`

[简体中文](../../zh/commands/gia-write_resub.md)

Write the graph in resubstitution format for separate analysis of replacement nodes and candidate signals. This example also writes a companion .sol file.

![GIA graph → Encode resubstitution → Problem and .sol files](../figures/gia-write_resub.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&write_resub case.resub
```

Output files · `case.resub` · `case.sol`

Example output

```text
Finished writing resub file "case.resub".
Finished writing solution file "case.sol".
```

## How it works

This produces both `case.resub` and `case.sol`. Keep the problem and solution together to avoid mixing designs.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&write_resub [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | Source · Listed in the parser string without a matching operation. Avoid this flag | — |
| `-h` | print the help message | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L181) · [`IoCommandWriteResub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4542)

Symbols in the handler · [`Gia_ManWriteResub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4544) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4566)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
