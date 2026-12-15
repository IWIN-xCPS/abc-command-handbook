# `rec_embed3`

[简体中文](../../zh/commands/rec_embed3.md)

Encode a six-input LMS library as compact C initializer data for a build that embeds the library.

![Six-input LMS library → Pack subgraph data → C initializer for embedding](../figures/rec_embed3.svg)

## When to use

This revision also accepts the undocumented `-d` to export the built-in library.

## Quick start

```abc
rec_embed3 -d built-in.aig
```

Output files · `built-in.aig`

## How it works

`-d` takes just an output path. The example is silent but `built-in.aig` contains 673080 bytes, matching the built-in library size reported by `&if -y`.

A subgraph library stores implementations by local function for later reuse. It has a lifecycle separate from the current network.

## Options

```text
rec_embed3 [-h] <library.aig> <data.inc>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-d` | Source · Decode the embedded library | — |
| `-h` | Show usage | — |

## Pitfalls

Check library generation, variable limits and initialization. Save needed records before switching libraries.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L117) · [`Abc_CommandRecEmbed3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1859)

Symbols in the handler · [`Lms_BuiltinWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1867) · [`Lms_EmbedWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L1868)

[`rec_start3`](rec_start3.md) · [`rec_add3`](rec_add3.md) · [`rec_ps3`](rec_ps3.md) · [Glossary](../glossary.md)
