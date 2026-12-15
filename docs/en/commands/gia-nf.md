# `&nf`

[简体中文](../../zh/commands/gia-nf.md)

Map GIA combinational logic into a loaded standard-cell library and record the selected gates and pin connections on the graph.

![Which matches disappear when the cut gets smaller? In teaching.genlib, AND3 can cover all three inputs at once. A two-leaf limit rules it out. The panels show one cone. The pilot example below counts the entire design.](../figures/gia-nf.svg)

## When to use

Use this after optimization in the `&` workspace to compare cell area and delay. Load gates with [`read_genlib`](read_genlib.md). For the ordinary network try [`map`](map.md). For FPGA lookup tables (LUTs) use [`&if`](gia-if.md).

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get -n
&nf
&put
print_stats
```

[`&put`](gia-put.md) rebuilds the ordinary network from cell bindings. The teaching library gives 15 cells, area 21.50, delay 4.90 and depth 5.

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get -n
&nf -K 2
&put
print_stats
```

Limiting cuts to two boundary signals gives 21 cells, area 22.00, delay 5.50 and depth 7. `-K 2` excludes cuts that could directly match `AND3` and the three-input `MUX2`.

## How it works

### Can a cut use a cell?

A cut separates a root from upstream signals that determine it. NF enumerates bounded priority cuts, computes truth tables and looks up matching cells. For three variables, `a·b·c` can use the teaching library’s `AND3`. A three-input XOR has no direct match in this library and still takes several gates with `-K 6`.

### Recover area within the timing budget

The mapper considers both polarities. It first selects by delay, then revises matches using required times propagated from outputs and estimates of sharing. Area flow divides upstream cost among expected users. Later exact-area rounds charge for cells actually added or removed from the current cover. Finally the mapper stores fanin signals and a gate ID for each used polarity. Watch the `Delay`, `Area` and `Ela` passes with `-v`.

## Options

`&nf [-K k] [-C c] [-F n] [-A n] [-R n] [-L n] [-E n] [-D n] [-Q n] [-M n] [-W n] [-Z file] [-akpqfvwh]`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-K` | 6 | Maximum cut leaves, 2 through 6. |
| `-C` | 16 | Priority cut budget per node. The parser accepts 1 to 32. Leave room for several candidates. |
| `-F` | 4 | Initial rounds, starting with delay then area flow. Keep at least one. |
| `-A` | 2 | Local exact-area rounds, independent of `-a`. Set to 0 to disable. |
| `-D` | auto | Positive integer delay target. |
| `-R` | 0 | Percentage relaxation when no delay target is supplied. |
| `-v` | off | Report quality and time per pass. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-k` | off | Extract XORs and multiplexers first. Disabled with choices or a timing manager. |
| `-L` | 3 | Fanout bound during coarsening. Help recommends at least 2. The parser accepts nonnegative values. |
| `-E` | 0 | Multi-input cut cost is leaf count plus n. Help recommends 0 to 100. Only nonnegativity is checked. |
| `-Q` | 0 | Internal required-time flexibility in inverter delays. |
| `-p` | off | Keep additional pin permutations for cells with unequal pin delays. |
| `-q` | off | Prune matches more aggressively when `-p` is off. |
| `-f` | off | Filter dominated matches by area and pin costs. |
| `-Z` | none | Write internal match information to a file. |
| `-M` | 0 | With `-Z`, a positive cap per slot selects `.bin` and `.gates` outputs. |
| `-a` | off | Set the experimental area flag. The SAT mapping branch is commented out. |
| `-W` | 5 | Undocumented verbosity limit, unused by the main NF path. |
| `-w` | off | Set extra verbosity. The associated debug print is commented out. |

## Pitfalls

- Help calls `-K` the LUT size. The target remains standard cells. Wider cuts cannot supply missing cell functions.
- Keep the library loaded until conversion back. Gate IDs depend on it. The example values serve only to compare the teaching model.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L93) · [`Abc_CommandAbc9Nf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L2146-L2371)
- [`Nf_ManSetDefaultPars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L2690-L2718) Initialize passes and matching policy.
- [`Nf_StoCreateGateAdd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L192-L254) Filter pin and phase matches.
- [`Nf_CutArea`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L847-L869) Compute cut cost.
- [`Nf_ManSetOutputRequireds`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L1467-L1508) Set output required times.
- [`Nf_ManPerformMappingIntTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L2724-L2818) Run cut enumeration, area flow and exact-area passes.
- [`Nf_ManDeriveMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaNf.c#L2416-L2468) Store the cell cover and optional match files.
