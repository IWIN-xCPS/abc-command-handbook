# `&read_stg`

[简体中文](../../zh/commands/gia-read_stg.md)

Read a state-transition graph and build a sequential AIG with K-hot encoding, using K asserted bits per state.

![State-transition graph → Use K active bits per state → Sequential AIG](../figures/gia-read_stg.svg)

## When to use

Study how a state encoding affects the circuit generated from a transition graph.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&read_stg -K 2 machine.stg
```

## How it works

With four code bits and `-K 2`, choosing two positions for ones gives six possible codes. Use `-v` to inspect the actual code assigned to each state.

Object IDs, complements and output order have to match the GIA encoding. Identify the graph that owns any auxiliary data before importing it.

## Options

```text
&read_stg [-K <num>] [-vh] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the K parameter for hotness of the encoding (1 <= K <= 5) | 1 |
| `-v` | toggles printing state codes | no |
| `-h` | print the command usage | — |

## Pitfalls

Read the file in a fresh session and check ports, registers and order. Rebuilding the graph can invalidate old indices.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L95) · [`Abc_CommandAbc9ReadStg`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L752)

Symbols in the handler · [`Gia_ManStgRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L800)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
