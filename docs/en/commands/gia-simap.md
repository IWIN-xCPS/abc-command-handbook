# `&simap`

[简体中文](../../zh/commands/gia-simap.md)

Install the simple cell library and search for an AIG mapping of bounded size using an external `kadical` solver. Prepare a compatible solver executable first.

![Simple cell library → Set mapping size bound → Search with external kadical](../figures/gia-simap.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
&simap -B 20
```

## How it works

`-B` bounds the solution size. On Windows the command invokes `kadical.exe`. If it reports `Simple mapping has failed`, first check that the solver can launch before changing the size bound.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
&simap [-BRCT num] [-fvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-B num` | the bound on the solution size | 0 |
| `-R num` | random number generator seed | 0 |
| `-C num` | the conflict limit | 0 |
| `-T num` | runtime limit in seconds | 0 |
| `-f` | toggles keeping the intermediate CNF file | no |
| `-v` | toggles verbose output | no |
| `-h` | prints the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L95) · [`Abc_CommandAbc9Simap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2384)

Symbols in the handler · [`Mio_IntallSimpleLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2386) · [`Gia_ManSimpleMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2387)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
