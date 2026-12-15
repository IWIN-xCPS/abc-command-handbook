# `print_stats`

[简体中文](../../zh/commands/print_stats.md)

Inspect the size and depth of ABC’s current network, with fields that depend on its representation.

![Why did 14 nodes turn into 20? In pilot, one SOP node can contain several product terms. After strash, each counted AND has exactly two inputs. Compare depth separately.](../figures/print_stats.svg)

## When to use

Check after reading, optimizing and mapping. Identify the counting unit before comparing runs. Use [`&ps`](gia-ps.md) for the GIA in the `&` workspace.

With `abc.rc` loaded, use `ps` for the command or `psb` for `print_stats -b`.

## Quick start

```abc
read examples/pilot.blif
print_stats -f
strash
print_stats
```

The first line describes a sum-of-products (SOP) network with 14 nodes, 19 product terms and 34 literals. [`strash`](strash.md) yields 20 two-input ANDs. Both have depth 7.

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
```

After [`map`](map.md) with the teaching library, the 13 nodes are cell instances. Area is 20.00, delay 4.90 and depth 4.

## How it works

`i/o` counts primary inputs and outputs. `lat` counts latches. In a logic network `edge` counts fanin connections and `nd` counts nodes. For example, `a·b + a·c` occupies one SOP node with two products and four literals. Factoring to `a·(b+c)` gives three literals. `-f` exposes this distinction. The two literal counts happen to agree on the example. An AND-inverter graph (AIG) reports primitive ANDs in `and`.

## Options

`print_stats [-fbdltmpgscuh]`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-f` | off | Add SOP and factored literal counts to SOP statistics. |
| `-m` | off | On a hashed AIG report XOR, multiplexer and AND statistics instead. |
| `-l` | off | Use a loaded LUT library to compute delay on a logic network. |
| `-u` | off | Estimate memory use. |
| `-t` | off | Report elapsed and cumulative time, resetting elapsed time. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-s` | off | Exclude one-input nodes from `nd`. |
| `-c` | off | Count only nodes with more than one input in `nd`. |
| `-p` | off | Estimate switching-related power. |
| `-g` | off | Estimate the glitching overhead for logic networks with at most six fanins per node. |
| `-b` | off | Compare logic networks and save improvements to a file ending in `_best.blif`. |
| `-d` | off | Accepted, but statistics dumping is commented out in this revision. |

## Pitfalls

- The help describes `-s` and `-c` in terms of outputs. The code tests inputs. `-b` can overwrite a file and compares depth, latch count and edge count in order.
- Interpret `lev` in the current representation. To locate the deepest output use [`print_level`](print_level.md).

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L93) · [`Abc_CommandPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L153-L263)
- [`Abc_NtkPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L292-L431) Choose fields by representation.
- [`Abc_NtkGetBufNum / Abc_NtkGetLargeNodeNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcUtil.c#L423-L451) Check fanin tests.
- [`Abc_NtkCompareAndSaveBest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L90-L144) Compare candidates and construct the output path.
