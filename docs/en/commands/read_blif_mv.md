# `read_blif_mv`

[简体中文](../../zh/commands/read_blif_mv.md)

Import multivalued BLIF. Check variable domains and encodings before comparing the resulting binary network.

![BLIF-MV variables → Encode value domains → Binary logic network](../figures/read_blif_mv.svg)

## When to use

Before running the example · [`read`](read.md) → [`write_blif_mv`](write_blif_mv.md)

## Quick start

```abc
read examples/pilot.blif
write_blif_mv case.mv
read_blif_mv case.mv
print_stats
```

Output files · `case.mv`

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     23  lev =  7
```

## How it works

This read gives 23 ANDs. Multivalued encoding and expansion affect the resulting binary structure.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_blif_mv [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle network check after reading | yes |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L127) · [`IoCommandReadBlifMv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L609)

Symbols in the handler · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L636)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`write_blif_mv`](write_blif_mv.md) · [Glossary](../glossary.md)
