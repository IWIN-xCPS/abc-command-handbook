# `read_eqn`

[简体中文](../../zh/commands/read_eqn.md)

Rebuild combinational logic from equations and inspect expressions and port names.

![Named equations → Resolve signal references → Combinational logic](../figures/read_eqn.svg)

## When to use

Before running the example · [`read`](read.md) → [`write_eqn`](write_eqn.md)

## Quick start

```abc
read examples/pilot.blif
write_eqn case.eqn
read_eqn case.eqn
print_stats
```

Output files · `case.eqn`

Example output

```text
case                          : i/o =   10/    3  lat =    0  nd =    14  edge =     29  aig  =    20  lev = 7
```

## How it works

Left-hand names define signals and references on the right define their fanins. This restores 14 logic nodes.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_eqn [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle network check after reading | yes |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L132) · [`IoCommandReadEqn`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1162)

Symbols in the handler · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1189)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`write_eqn`](write_eqn.md) · [Glossary](../glossary.md)
