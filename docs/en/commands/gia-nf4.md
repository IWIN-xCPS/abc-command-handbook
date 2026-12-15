# `&nf4`

[简体中文](../../zh/commands/gia-nf4.md)

Map to single-output cells, considering repeated pin connections for cut widths of at least five and arithmetic matches at six.

![Single-output cells → Try repeated pins at K ≥ 5 → Match wider cuts](../figures/gia-nf4.svg)

## When to use

Before running the example · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf4
&put
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    15  edge =     30  area =21.00  delay = 4.70  lev = 6
```

## How it works

This cover has six levels, one more than `&nf2`, yet estimated delay falls from 4.90 to 4.70. Cell pin delays vary, so ranking covers by level count alone can reverse their timing order.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
&nf4 [-KCFAR <num>] [-D float] [-abpvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-K <num>` | Help entry · maximum cut size (2 to 6) | 6 |
| `-C <num>` | Help entry · maximum retained cuts (2 to 127) | 48 |
| `-F <num>` | Help entry · number of delay and area flow rounds (at least 1) | 3 |
| `-A <num>` | Help entry · number of exact area recovery rounds | 2 |
| `-R <num>` | Help entry · cell recovery rounds (2 or more allow two-cell decompositions) | 2 |
| `-D float` | Help entry · mapping delay constraint | best found |
| `-a` | Help entry · toggle area-only mapping | no |
| `-b` | Help entry · toggle arithmetic matching at K = 6 | yes |
| `-p` | Help entry · toggle matching pin permutations | no |
| `-v` | Help entry · toggle verbose printout | no |
| `-h` | Help entry · print the command usage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L92) · [`Abc_CommandAbc9Nf4`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2130)

Symbols in the handler · [`Abc_CommandAbc9Nf3Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2132)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
