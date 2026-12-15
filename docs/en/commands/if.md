# `if`

[简体中文](../../zh/commands/if.md)

Map the current network to FPGA lookup tables (LUTs) to compare logic counts and depth at different LUT sizes.

![Node counts and levels on adder8 across LUT widths and objectives](../figures/if.svg)

## When to use

To estimate how many levels a design needs with four-input LUTs, start with `if -K 4`. It replaces the ordinary ABC network. If the graph is in ABC9’s GIA workspace, use [`&if`](gia-if.md).

The `abc.rc` preset `sif` runs `if -s`, changing the mapping options.

## Quick start

Compare the depth of the AND-inverter graph (AIG) with the four-input LUT mapping.

```abc
read examples/pilot.blif
strash
print_stats
if -K 4
print_stats
```

This AIG starts with 20 two-input AND nodes (`and`) at depth 7. Mapping produces 7 logic nodes (`nd`) at depth 3. The final `lev` measures depth in mapped logic nodes.

Reload the same input and change only the LUT width.

```abc
read examples/pilot.blif
strash
if -K 6
print_stats
```

This run yields 5 logic nodes in 2 levels. Wider LUTs absorb more of this particular design. To study the area objective separately, repeat one run at the same K with `-a`.

### Controlled comparison

Each entry gives **mapped nodes / levels**. Compare objectives at four inputs per LUT before varying the width.

| Design | `if -K 3` | `if -K 4` | `if -K 4 -a` | `if -K 6` |
| --- | --- | --- | --- | --- |
| `pilot` | 8 / 4 | 7 / 3 | 7 / 3 | 5 / 2 |
| `shared` | 4 / 2 | 3 / 1 | 3 / 1 | 3 / 1 |
| `adder8` | 16 / 8 | 18 / 6 | 16 / 8 | 12 / 4 |
| `mux16` | 15 / 4 | 13 / 4 | 13 / 4 | 5 / 2 |
| `i10` | 1252 / 24 | 862 / 17 | 842 / 26 | 612 / 11 |

With a six-level budget for `adder8`, the default four-input solution just fits. Adding `-a` saves 2 nodes but takes 8 levels. On `mux16`, increasing width from three inputs to four saves 2 nodes at the same depth of 4. Restrict the search to supported widths, then compare counts among solutions that meet the depth budget.

Start ABC at the handbook root with `abc.rc` loaded. Run `read examples/lab/adder8.blif; strash; if -K 4; print_stats; cec examples/lab/adder8.blif`. Use a fresh session for each comparison. Replace only `if -K 4` with another command from the header. The final `cec` checks equivalence against the input.

Find `pilot` in `examples/` and the other three BLIF designs in `examples/lab/`. The external `i10` input is not bundled. See [inputs and reproduction](../experiments.md).

## How it works

Suppose four signals form a boundary across every input path to a node. These signals form a cut. If they determine the node’s value, a single four-input LUT can implement everything between the boundary and the node, even when it spans several AND levels.

The IF mapper combines candidate cuts from inputs to outputs and keeps a shortlist of priority cuts per node. By default it compares several starting covers, recovers area using estimated sharing, then measures the local cost of replacements in the current cover. [`dch`](dch.md) can supply more equivalent structures before mapping.

### Work through the longest chain in the example

Consider `match` alone. It ANDs eight inputs. With four-input LUTs the first LUT reads four inputs, the next takes that result and three new inputs, and a third absorbs the last input. This chain takes three LUTs at depth three. Compute two four-input groups in parallel and combine them to use the same three LUTs at depth two.

There is a useful lower bound. The first LUT takes at most K original inputs. Each additional LUT needs at least one input connection to link the network. An n-input AND therefore needs at least ⌈(n−1)/(K−1)⌉ LUTs. For n = 8 this gives three for K = 4 and two for K = 6. This bound considers `match` in isolation. Other outputs may share logic, so adding separate bounds can overcount.

### Which cuts reach the next round?

IF combines cuts from the two fanins, counting repeated signals once. A cut with more than K leaves cannot fit directly in one LUT. Remaining candidates undergo containment filtering and ranking under the `-C` limit. For example, `{a,b}` and `{b,c}` merge into just three signals. To explore more candidates without changing hardware capacity, hold K fixed and increase `-C`.

With unit delay, the output time for a cut is the latest leaf arrival plus one. Leaf times 0, 1 and 2 give an output time of 3. A root required time of 4 lets each LUT input arrive as late as 3, leaving room for replacements.

### How does sharing affect area?

Area flow estimates first. Suppose the root LUT costs 1 and its only upstream LUT is expected to have two users. The estimate here is 1 + 1/2 = 1.5. Exact-area passes then use the current cover, testing removal of an old cut and addition of a new one. Only logic losing its last reference can disappear. Exactness applies to a local change. The overall search remains heuristic.

### Why can the final node count change?

ABC traces selected cuts back from the outputs and rebuilds only the functions needed by the cover. Ordinary `if` also separates combinational output drivers, duplicating a driver where necessary or using buffers with `-o`. Check the final [`print_stats`](print_stats.md). [`&if`](gia-if.md) stores the mapping on a GIA, where [`&ps`](gia-ps.md) reports it on the `Mapping` line. Match preprocessing too. Running `if` directly on an unhashed network invokes automatic balancing.

## Options

`if [-K n] [-C n] [-D d] [-a] [-v] …`. Use integers for `n` and floating-point values for `d`. Each flag without a value except `-h` toggles its setting.

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-K n` | library | Maximum inputs per LUT. The initial library has four inputs. An explicit `-K` bypasses it and accepts 2–32. |
| `-C n` | 8 | Keep up to 1–4095 priority cuts per node. Larger limits explore more candidates. |
| `-D d` | auto | Positive floating-point delay target. The mapper chooses a target if omitted. |
| `-a` | off | Favor area when ranking candidates. |
| `-F n` | 1 | Area-flow recovery rounds, a nonnegative integer. This estimates each node’s share of the cost. |
| `-A n` | 2 | Exact-area recovery rounds, a nonnegative integer. Evaluate local area changes using actual references in the current cover. |
| `-v` | off | Report statistics for each mapping round. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-R n` | 0 | Relax delay by a nonnegative integer percentage. |
| `-E d` | 0.005 | Tolerance for cost comparisons, from 0 to 1. |
| `-q` | on | Try multiple starting solutions. Area mode skips this preprocessing. |
| `-r` | on | Expand or shrink the best cuts. Disabled for choices or cut minimization. |
| `-e` | on | Include edge cost when ranking cuts. |
| `-p` | off | Consider switching activity in cut ranking. |
| `-m` | off | Drop inputs that do not affect a cut function. Requires truth tables. |
| `-t` | off | Select the average-depth strategy. |
| `-G n` | 0 | Limit AND/OR fan-in to `n ≥ 2`. Overrides K and enables truth tables. |
| `-X n` | 0 | Delay cost of an AND in LUT library units. |
| `-Y n` | 0 | Area cost of an AND in LUT library units. |
| `-W d` | 0 | Parse a nonnegative wire delay. The ordinary `if` path has no visible code charging it to the delay model. |
| `-N n` | 0 | Set the maximum non-decomposable node size, `n ≥ 2`. The parser stores this value, with no observable backend use. |
| `-l` | off | Prioritize delay on latch paths and area elsewhere. |
| `-o` | off | Decouple combinational output drivers with buffers or inverters. The default allows gate duplication. |
| `-f` | off | Write binary data. K ≤ 6 dumps cut data. Larger K requires truth tables. |

### Structures and specialized modes

| Option | Initial value | Effect |
| --- | --- | --- |
| `-S str` | unset | Specify a two- or three-LUT structure, such as `44` or `555`. |
| `-J str` | unset | Select the newer structure check. The parser accepts two or three characters. Use two as suggested by the help, e.g. `44`. |
| `-T n` | 0 | In a three-LUT decomposition, allow (0), forbid (1) or require (2) the second leaf LUT to use the first leaf’s output. |
| `-s` | off | Evaluate LUT structures for delay with `-S`. |
| `-z` | off | Derive individual LUTs from the selected structures. |
| `-Z n` | unset | Use n-input LUTs for delay-driven decomposition. Set n to 3–6 with `n < K` and `4 ≤ K ≤ 11`. |
| `-U n` | unset | Same size limits as `-Z`. Calls `acd2_decompose` where `-Z` uses `acd_decompose`. |
| `-g` | off | Optimize delay by balancing sums of products (SOP). |
| `-x` | off | Optimize delay by balancing disjoint-support decompositions (DSD). Incompatible with `-S` and `-J`. |
| `-n` | off | Compute a DSD for each cut function. |
| `-k` | off | Match cuts with a precomputed DSD manager. |
| `-c` | off | Use the truth-table computation path with input permutations. |
| `-d` | off | Resynthesize local logic by bi-decomposition for ordinary mappings with K ≤ 8. |
| `-b` | off | Check cut functions by BAT table lookup for K = 4–6. |
| `-y` | off | Use a recorded library started by `rec_start3`. Its input count must equal K. |
| `-u` | off | Use a SAT synthesis library started by `bms_start` with at least K inputs. |
| `-i` | off | Check cofactoring variables. K must be odd. |

## Pitfalls

- Without `-K`, `if` requires the current LUT library. On an unhashed network it first attempts [`strash`](strash.md) and [`balance`](balance.md).
- Mapping can continue when `-D` is infeasible. LUT depth alone does not determine post-route delay in nanoseconds.
- For `-S` and `-J`, the effective K range is 6–15. Truth-table modes cap K at 15. The `-g`, `-x` and `-y` modes convert the result back to an AIG.
- The usage line lists `-M`, but this `if` parser rejects it. The `-K` input check accepts 2. The separate command `ifif` has its own handler.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L105-L113) · `abcMapLut.c`
- [Option parsing](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1728-L2020) · `abcMapLut.c`
- [Constraints and network conversion](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2021-L2310) · `abcMapLut.c`
- [Mapping and rebuilding the network](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIf.c#L107-L195) · `abcIf.c`
- [Defaults](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L45-L66) · `ifCore.c`
- [Initial LUT library](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L55-L62) · `ifCom.c`
- [Input limits](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/if.h#L52-L55) · `if.h`
- [Delay search and area recovery](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L126-L186) · `ifCore.c`
- [Relaxation and timing targets](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTime.c#L381-L399) · `ifTime.c`
- [Three-LUT topology constraints](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDec16.c#L1995-L2001) · `ifDec16.c`
- [Binary dump contents](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMan.c#L350-L392) · `ifMan.c`
- [`If_ObjPerformMappingAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L163-L306) Merge and filter fanin cuts.
- [`If_ObjPerformMappingChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L603-L674) Add cuts from equivalent implementations.
- [`If_CutAreaFlow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L927-L952) Allocate costs by estimated references.
- [`If_CutAreaDerefed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L1056-L1120) Evaluate local area under the current cover.
- [`Abc_NtkFromIf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIf.c#L316-L369) Reconstruct the network and separate output drivers.

[Combinational and Sequential Mapping with Priority Cuts](https://people.eecs.berkeley.edu/~alanmi/publications/2007/iccad07_map.pdf#page=4) explains why retaining a shortlist of cuts works. [Improvements to Technology Mapping for LUT-Based FPGAs](https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf#page=7) compares area flow with local exact-area recovery.
