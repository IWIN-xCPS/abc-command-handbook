# `read_bench`

[简体中文](../../zh/commands/read_bench.md)

Parse BENCH gate connectivity and check input, output and latch counts after loading.

![BENCH gate list → Connect gates and latches → Network with named ports](../figures/read_bench.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`write_bench`](write_bench.md)

Aliases and shortcuts · `rb`

## Quick start

```abc
read examples/pilot.blif
strash
write_bench case.bench
read_bench case.bench
print_stats
```

Output files · `case.bench`

Example output

```text
case                          : i/o =   10/    3  lat =    0  nd =    20  edge =     40  cube =    20  lev = 7
```

## How it works

Gate connections become logic nodes. This example reads back 20 nodes, ready for structural hashing and comparison.

Formats impose different rules for ports, functions, latches and initial values. A conversion needs a representation the target can encode.

## Options

```text
read_bench [-ch] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | toggle network check after reading | yes |
| `-h` | prints the command summary | — |

## Pitfalls

Round-trip a small file and compare names and reset values. Preserve the original before exporting.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L128) · [`IoCommandReadBench`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L665)

Symbols in the handler · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L692)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [`write_bench`](write_bench.md) · [Glossary](../glossary.md)
