# `&nf2`

[简体中文](../../zh/commands/gia-nf2.md)

Guide candidate selection by the available standard cells. Use `-t` to preprocess constant and repeated pin connections.

![Available library cells → Preprocess ties with -t → Match candidate pin patterns](../figures/gia-nf2.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf2
&put
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     31  area =21.50  delay = 4.90  lev = 5
```

## How it works

The example’s 15 cells have a combined area of 21.50. Keep the same library for comparisons because its entries supply the area weight of each gate type.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
&nf2 [-KCFAR num] [-D float] [-apqtvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | the maximum cut size (2 <= num <= 6) | 6 |
| `-C num` | the maximum retained cuts (2 <= num <= 127) | 127 |
| `-F num` | the number of delay and area flow rounds | 1 |
| `-A num` | the number of exact area recovery iterations | 1 |
| `-R num` | maximum NF3 cell recovery rounds after NF2 mapping (0..1000) | 0 |
| `-D float` | sets the mapping delay constraint | best found |
| `-a` | toggles area-only mapping (ignores delay constraints) | no |
| `-p` | toggles pin permutations | no |
| `-q` | toggles quick matching | no |
| `-t` | toggles library preprocessing for constant/repeated pins | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L90) · [`Abc_CommandAbc9Nf2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1891)

Symbols in the handler · [`Nf2_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1899) · [`Nf2_ManPerformMappingTied`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1954) · [`Nf2_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1954) · [`Nf3_ManRecoverTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L1962)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
