# `read_baf`

[简体中文](../../zh/commands/read_baf.md)

Restore a network from ABC's binary AIG format. Use the AIGER reader for AIGER files.

![Read a binary BAF → Restore its AND graph → Check the pilot round trip · The sample returns with 10 inputs, 3 outputs and depth 7. Use the reader corresponding to the exact binary format.](../figures/read_baf.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`write_baf`](write_baf.md)

## Quick start

```abc
read examples/pilot.blif
strash
write_baf case.baf
read_baf case.baf
print_stats
```

Output files · `case.baf`

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## How it works

This round trip preserves 20 ANDs and seven levels. Follow matching statistics with an equivalence check on real designs.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_baf [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle network check after reading | yes |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L124) · [`IoCommandReadBaf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L407)

Symbols in the handler · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L434)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [`write_baf`](write_baf.md) · [Glossary](../glossary.md)
