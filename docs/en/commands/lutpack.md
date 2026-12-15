# `lutpack`

[简体中文](../../zh/commands/lutpack.md)

Rewrite local regions of a mapped LUT network under limits on region size and added levels.

![Local LUT region → Rewrite with -L 0 → No extra levels allowed](../figures/lutpack.svg)

## When to use

The example uses a LUT-mapped network in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`if`](if.md)

Aliases and shortcuts · `lp`

## Quick start

```abc
read examples/pilot.blif
strash
if -K 4
lutpack
print_stats
```

Example output

```text
pilot                         : i/o =   10/    3  lat =    0  nd =     7  edge =     24  aig  =    25  lev = 3
```

## How it works

The default `-L 0` allows no extra levels. The example remains at 7 LUTs and 3 levels while their internal function representation changes to `aig = 25`.

A K-input LUT can implement a function of up to K leaves. Mapping selects local functions to cover the logic needed at the outputs.

## Options

```text
lutpack [-NQSL <num>] [-szfovwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the max number of LUTs in the structure (2 <= num) | 4 |
| `-Q <num>` | the max number of LUTs not in MFFC (0 <= num) | 3 |
| `-S <num>` | the max number of LUT inputs shared (0 <= num <= 3) | 0 |
| `-L <num>` | max level increase after resynthesis (0 <= num) | 0 |
| `-s` | toggle iteration till saturation | yes |
| `-z` | toggle zero-cost replacements | no |
| `-f` | toggle using only first node and first cut | no |
| `-o` | toggle using old implementation | no |
| `-v` | toggle verbose printout | no |
| `-w` | toggle detailed printout of decomposed functions | no |
| `-h` | print the command usage | — |

## Pitfalls

Hold K and the input network fixed. Compare LUT count and depth together since extra LUTs can shorten a critical path.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L94) · [`Abc_CommandLutpack`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L412)

Symbols in the handler · [`Lpk_Resynthesize`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L522)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
