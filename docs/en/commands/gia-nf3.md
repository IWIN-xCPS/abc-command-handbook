# `&nf3`

[简体中文](../../zh/commands/gia-nf3.md)

Recover area structurally after cell mapping. With `-R` at least 2 the search can consider local two-cell decompositions.

![Cell mapping → Try two cells with -R 2 → Recover area structurally · Relative to &nf2 on this library, delay drops but area rises. Area recovery is a local objective.](../figures/gia-nf3.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf3
&put
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    24  edge =     44  area =25.00  delay = 3.20  lev = 4
```

## How it works

Compared with `&nf2` on the same library, delay falls from 4.90 to 3.20 and area rises from 21.50 to 25.00. Of those two results, only the latter meets a delay limit of four.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
&nf3 [-KCFAR num] [-D float] [-asvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K num` | Help entry · the maximum cut size (2 <= num <= 6) | 6 |
| `-C num` | Help entry · the maximum retained cuts (2 <= num <= 127) | 127 |
| `-F num` | Help entry · maximum delay and area flow rounds | 8 |
| `-A num` | Help entry · maximum exact area recovery rounds | 6 |
| `-R num` | Help entry · cell recovery rounds (2+ allow two-cell decompositions) | 1 |
| `-D float` | Help entry · sets the mapping delay constraint | best found |
| `-a` | Help entry · toggles area-only mapping (ignores delay constraints) | no |
| `-s` | Help entry · toggles construction-proved synthesis choices | yes |
| `-v` | Help entry · toggles printing verbose information | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L91) · [`Abc_CommandAbc9Nf3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2120)

Symbols in the handler · [`Abc_CommandAbc9Nf3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2122)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
