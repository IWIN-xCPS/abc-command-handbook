# `read_jsonc`

[简体中文](../../zh/commands/read_jsonc.md)

Build a network from a JSONC netlist. Check the library and cell names first.

![JSONC netlist → Resolve library cells → Logic network](../figures/read_jsonc.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`write_jsonc`](write_jsonc.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_jsonc cells.json
read_jsonc cells.json
print_stats
```

Output files · `cells.json`

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    13  edge =     28  area =20.00  delay = 4.90  lev = 4
```

## How it works

The example rebuilds 13 nodes from cell connections. Verify gate names and pin order before timing analysis.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
read_jsonc [-h] <file>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-h` | prints the command summary | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L143) · [`IoCommandReadJsonc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1891)

Symbols in the handler · [`Jsonc_ReadNetwork`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1893)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`write_jsonc`](write_jsonc.md) · [Glossary](../glossary.md)
