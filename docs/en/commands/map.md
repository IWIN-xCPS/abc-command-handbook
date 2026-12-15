# `map`

[简体中文](../../zh/commands/map.md)

Implement the current network’s combinational logic with standard cells and estimate delay and area using the library model.

![Two cascaded AND2 cells versus one AND3 in the teaching library](../figures/map.svg)

## When to use

To see which gate implements an XOR or whether a path can lose a gate stage, load the target library with [`read_genlib`](read_genlib.md) and run `map`. For a GIA, try [`&nf`](gia-nf.md). For FPGA lookup tables, use [`if`](if.md).

Both runs explicitly call [`strash`](strash.md) to start from the same AND-inverter graph (AIG). The library uses illustrative costs.

## Quick start

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
print_gates
```

The default gives 13 cells, area 20.00, delay 4.90 and 4 levels. `print_gates` shows total area per type. The three `AND3` cells cost 2 each, giving 6. Change just the objective next.

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map -a
print_stats
print_gates
```

With `-a` the result has 14 cells, area 20.00, delay 5.00 and 5 levels. The histogram loses one `AND2` and gains one `NAND2` and one `INV`. The net area change is −1.5 + 1 + 0.5 = 0. Keep the faster default result here.

### Controlled comparison

Each entry gives **cells / area / delay**. Both modes use the same teaching library. Compare values within that model.

| Design | `map` | `map -a` |
| --- | --- | --- |
| `pilot` | 13 / 20.00 / 4.90 | 14 / 20.00 / 5.00 |
| `shared` | 5 / 6.00 / 1.50 | 5 / 6.00 / 1.50 |
| `adder8` | 44 / 66.50 / 13.30 | 40 / 64.00 / 13.40 |
| `mux16` | 32 / 42.50 / 5.70 | 17 / 38.50 / 6.00 |
| `i10` | 2042 / 2621.50 / 35.60 | 2018 / 2588.50 / 41.30 |

For `mux16`, `-a` saves 15 cells but only 4.00 area units. Logic depth falls from 7 to 4 while delay rises from 5.70 to 6.00. Different gates and pins have different delays. With a hypothetical required time of 5.80, only the default result here meets the target.

Start ABC at the handbook root with `abc.rc` loaded. Run `read_genlib examples/mapping/teaching.genlib; read examples/lab/mux16.blif; strash; map; print_stats; cec examples/lab/mux16.blif`. Use a fresh session for each comparison. Change only `map` to `map -a` and recheck `area` and `delay`. The final `cec` checks equivalence against the input.

Find `pilot` in `examples/` and the other three BLIF designs in `examples/lab/`. The external `i10` input is not bundled. See [inputs and reproduction](../experiments.md).

## How it works

### From a cone of logic to candidate gates

Let `x = a·b` and `y = x·c`. Walk back from `y` toward the inputs. A set of signals that intercepts every path is a cut. The function on `{x,c}` is a two-input AND. On `{a,b,c}` it is a three-input AND. The mapper computes cut truth tables and looks up implementations, considering both output polarities. If a consumer needs `¬x`, a `NAND2` could save a separate inverter.

The library represents candidates as supergates. A candidate can describe a tree of gates. Loading GENLIB alone does not guarantee exhaustive enumeration of gate combinations. Equivalent structures from [`dch`](dch.md) can expose additional cuts at the same root.

### Work out the cost of sharing

Assume simultaneous input arrivals and zero wire cost. Two `AND2` gates in series cost 3 area units and 2 delay units. A single `AND3` costs 2 and takes 1.3. If another consumer also needs `x`, the three-input implementation must keep the `AND2` for `x`, bringing total area to 3.5. Reusing `x` still costs 3. Savings depend on which old gates can actually disappear.

### From minimum delay to area recovery

The first pass propagates arrivals toward the outputs. For a single transition direction, the gate arrival is the maximum over inputs of input arrival plus the delay of that pin. Required times then propagate back from the outputs. Where timing has slack, a smaller, slower gate may fit.

By default the mapper estimates shared costs with area flow, then uses references in the current cover to recover area locally and explore phase changes. Finally it follows selected matches from the outputs to reconstruct the network. Use `-r` to measure the effect of disabling recovery. For a specific time budget, try `-D` on its own and check final `delay`.

## Options

`map [-D t] [-A a] [-B b] [-F f] [-S s] [-G g] [-M n] [-arspfuovh]`

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-D` | auto | Positive global required time. The result can exceed an infeasible target. |
| `-a` | off | Relax the target to infinity, overriding `-D` and enabling output buffering during reconstruction. |
| `-r` | on | Toggle area recovery. Specify once to stop after initial matching. |
| `-v` | off | Report pass statistics and runtime. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-A` | 0 | Scale area for matching by fanin count raised to a. |
| `-B` | 0 | Scale delay for matching by fanin count raised to b. |
| `-F` | 0 | Nonnegative logarithmic fanout delay coefficient. |
| `-S` | 0 | Positive input slew when deriving a library from SCL. The default depends on the library. |
| `-G` | 250 | Positive gain for library derivation from SCL. |
| `-M` | 0 | Omit classes with fewer than n members when deriving a library from SCL. |
| `-s` | off | Sweep equivalent nodes after mapping. |
| `-p` | off | Target switching activity in place of the default exact-area rounds. |
| `-f` | off | Restrict wide cuts at high-fanout nodes. |
| `-u` | off | Use an existing standard-cell usage profile in matching. |
| `-o` | off | Use buffers where combinational outputs need separate drivers. |

## Pitfalls

- For an input without structural hashing, ABC hashes and balances first. Explicit `strash` skips that automatic balancing. Keep preprocessing identical across trials.
- `lev` counts levels. `delay` depends on the library model. Use post-route timing analysis for physical timing.
- [`unmap`](unmap.md) removes cell bindings before retargeting. Reload the original design to recover the exact starting point.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L79) · [`Abc_CommandMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L737-L968)
- [`Abc_NtkMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMap.c#L62-L185) Prepare the library, set costs and invoke the mapper.
- [`Map_Mapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperCore.c#L50-L227) Schedule initial matching and recovery.
- [`Map_MappingCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperCut.c#L172-L225) Compute cuts for internal nodes.
- [`Map_MappingTruths`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperTruth.c#L47-L98) Compute truth tables and phase matches.
- [`Map_MatchCompare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperMatch.c#L77-L121) Compare timing and area.
- [`Map_TimeComputeRequiredGlobal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperTime.c#L385-L414) Handle tight and loose targets.
- [`Abc_NtkFromMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMap.c#L483-L546) Reconstruct the cell network from its cover.

Mishchenko et al., [Technology Mapping with Boolean Matching, Supergates and Choices](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_map.pdf), explains how Boolean matching, supergates and structural choices expand the search.
