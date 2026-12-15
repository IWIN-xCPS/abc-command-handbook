# `read_bblif`

[简体中文](../../zh/commands/read_bblif.md)

Import binary BLIF and pair it with write_bblif to test a network round trip.

![Binary BLIF → Decode logic records → Network for write_bblif](../figures/read_bblif.svg)

## When to use

Before running the example · [`read`](read.md) → [`write_bblif`](write_bblif.md)

## Quick start

```abc
read examples/pilot.blif
write_bblif case.bblif
read_bblif case.bblif
print_stats
```

Output files · `case.bblif`

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

This write and read restores 10 inputs and three outputs. Use the matching reader to decode the binary contents.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_bblif [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle network check after reading | yes |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L125) · [`IoCommandReadBblif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L462)

Symbols in the handler · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L489)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`write_bblif`](write_bblif.md) · [Glossary](../glossary.md)
