# `&if`

[简体中文](../../zh/commands/gia-if.md)

`&if` groups the circuit’s logic into lookup tables (LUTs). For example, `&if -K 4` allows up to four inputs per table. Run `&ps` to see how many tables you need and how many lie on the longest path.

![A four-input AND using two three-input LUTs](../figures/gia-if.svg)

## When to use

To estimate LUT count and depth for an FPGA, first check where your circuit lives. Use `&if` in the GIA workspace after importing the circuit with `&get` or creating choices with [`&dch`](gia-dch.md). For a circuit in the ordinary workspace, use [`if`](if.md).

## Quick start

How many LUTs does this circuit need with a four-input limit?

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&ps
```

Read the `Mapping` line. Here it reports 7 LUTs (`lut`), 24 input connections (`edge`) and a maximum depth of 3 (`lev`). The preceding `lev = 7` measures the underlying AIG.

Try structural choices on the same input.

```abc
read examples/pilot.blif
strash
&get
&dch
&if -K 4
&ps
```

This example still has 7 LUTs and 24 connections, now at depth 2. The printed `K` is the widest LUT actually used, which can be smaller than the requested limit.

### Controlled comparison

Each run goes from `strash` to `&get` without choices. Read **LUT count / LUT levels**. The last two columns vary one setting at K = 4, the area objective or the cut limit.

| Design | K = 3 | K = 4 | K = 6 | K = 4 `-a` | K = 4 `-C 4` |
| --- | --- | --- | --- | --- | --- |
| `pilot` | 8 / 4 | 7 / 3 | 5 / 2 | 7 / 3 | 7 / 3 |
| `shared` | 4 / 2 | 3 / 1 | 3 / 1 | 3 / 1 | 3 / 1 |
| `adder8` | 16 / 8 | 18 / 6 | 12 / 4 | 16 / 8 | 18 / 6 |
| `mux16` | 15 / 4 | 13 / 4 | 5 / 2 | 13 / 4 | 13 / 4 |
| `i10` | 1241 / 24 | 851 / 17 | 601 / 11 | 831 / 26 | 856 / 17 |

Suppose `i10` is limited to four-input LUTs and 17 levels. `-a` saves 20 LUTs but exceeds the budget by nine levels. `-C 4` stays at 17 but needs five more LUTs. Try [`&dch`](gia-dch.md) first at the same K. That run gives 742 / 12. Consider K = 6 only if the target supports wider LUTs.

[Glossary](../glossary.md) · [Method and inputs](../experiments.md)

## How it works

### How much logic fits in one LUT

Start at an AND node and draw a boundary toward its inputs. If every path from a primary input to the node crosses at least one boundary signal, those signals form a **cut**. The signals are its leaves and the node is its root. A **K-feasible cut** has at most K distinct leaves. One K-input lookup table (LUT) can implement the entire Boolean function from those leaves to the root.

Take `u = a·b`, `v = c·d` and `z = u·v`. Assume z is the only output, all primary inputs arrive together and each LUT adds one unit of delay.

| K | Candidate cut at z | LUTs needed before the root | Total LUTs | Levels |
| --- | --- | --- | --- | --- |
| 3 | `{u, v}` | Compute u and v separately | 3 | 2 |
| 3 | `{u, c, d}` | Compute only u first. The root LUT implements `u·c·d` | 2 | 2 |
| 4 | `{a, b, c, d}` | None. The root LUT does everything | 1 | 1 |

At K = 3, the four primary inputs cannot fit in one LUT. Yet using three leaves at the root saves one LUT over using two. **A smaller cut can cost more across the network.**

### How IF selects priority cuts

IF visits nodes in topological order. It pairs cuts from the two fanins and takes the union of their leaves, counting shared leaves once. Unions larger than K are discarded. For the same root, a cut whose leaves contain all the leaves of another feasible cut can usually be dropped. IF ranks survivors by the current objective and keeps up to eight priority cuts per node by default (`-C`). It usually appends a trivial one-node cut so later nodes can use the result itself as a leaf.

When [`&dch`](gia-dch.md) has supplied equivalent implementations, IF pools their cuts at the representative, filters them and ranks them again. Increasing `-C` retains more existing boundaries. `&dch` can introduce boundaries absent from the original graph. Both may increase search effort, and neither guarantees a global optimum.

### Delay, area flow and exact area

1. **Estimate arrival times.** With unit-delay LUTs, the root arrives at `1 + max(leaf arrival times)`. The second row above gives `1 + max(1, 0, 0) = 2`. Default preprocessing tries two delay rankings and one area ranking. Each round works backwards from output requirements to determine how late each node can arrive.
2. **Estimate sharing with area flow.** The default is one `-F` recovery round. A cut’s area flow equals its own LUT area plus its share of each leaf’s upstream area flow. Suppose the root costs 1, u has flow 1 and two estimated users, and the other leaves are primary inputs. The score is `1 + 1/2 = 1.5`. An unreferenced leaf contributes its full cost. The fractional score is an estimate.
3. **Measure a local replacement with exact area.** The default is two `-A` recovery rounds. Temporarily disconnect the old cut and try adding a candidate. Charge an upstream LUT and follow its inputs only when its reference count rises from zero to one. If another output already needs u, this trial adds only the root at cost 1. If only z needs u, the cost is 2. Exactness applies to this local change under the current cover.
4. **Extract the cover from the outputs.** Follow selected cuts back through their leaves and count shared LUTs once. In the second row, z absorbs the logic of v, so v needs no separate LUT. IF records the roots and leaves of the LUTs actually used in the GIA mapping table. The ordinary ABC network stays unchanged.

### Choosing the next experiment

- **Tight timing.** Fix K to the target architecture. Read `-v`, then try a larger `-C` or add `&dch` one at a time. Mapping can continue with a warning when `-D` is infeasible. Check the final depth or delay report.
- **Tight area.** Compare recovery with `-F` and `-A`. Try `-R` if you can relax delay. For ordinary combinational mapping, `-a` skips the usual backwards propagation of required times. Do not rely on `-a` with `-D` alone to enforce a hard deadline.
- **AIG depth only.** Consider [`balance`](balance.md) first. LUT depth and AIG depth count different kinds of levels. Neither directly gives post-route delay.

## Options

`&if [-K n] [-C n] [-D d] [-a] [-v] …`. Use integers for `n` and floating-point values for `d`. Flags without values toggle their settings. **`-h` also runs the mapper.**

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
| `-h` | off | Rehash the AIG after mapping. This flag does not request help. |
| `-w` | off | Print the delay trace. |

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
| `-W d` | 0 | Temporarily add a nonnegative wire delay to the LUT library. Explicit `-K` bypasses this library. |
| `-l` | off | Filter the functions allowed on six-input LUTs. |
| `-o` | off | Set the output decoupling flag. The GIA backend shows no use of this flag in this revision. |

### Structures and specialized modes

| Option | Initial value | Effect |
| --- | --- | --- |
| `-S str` | unset | Specify a two- or three-LUT structure, such as `44` or `555`. |
| `-J str` | unset | Use the newer structure check with a two-digit LUT structure, e.g. `44`. |
| `-T n` | 0 | In a three-LUT decomposition, allow (0), forbid (1) or require (2) the second leaf LUT to use the first leaf’s output. |
| `-s` | off | Evaluate LUT structures for delay with `-S`. |
| `-z` | off | Derive individual LUTs from the selected structures. |
| `-Z n` | unset | Use n-input LUTs for delay-driven decomposition. Set n to 3–6 with `n < K` and `4 ≤ K ≤ 11`. |
| `-g` | off | Optimize delay by balancing sums of products (SOP). |
| `-x` | off | Optimize delay by balancing disjoint-support decompositions (DSD). Incompatible with `-S` and `-J`. |
| `-n` | off | Compute a DSD for each cut function. |
| `-k` | off | Match cuts with a precomputed DSD manager. |
| `-c` | off | Use the truth-table computation path with input permutations. |
| `-y` | off | Optimize delay with a recorded library. Defaults to K = 6 and loads the built-in six-input library if needed. |
| `-d` | off | Run specialized truth-table matching, forcing K to 4. |
| `-b` | off | Use `If_MatchCheck1` for six-input cuts. Requires K ≤ 6. |
| `-i` | off | Use `If_MatchCheck2` for full-width K-input cuts. Requires K ≤ 6. |
| `-f` | off | Enable the `Check75` decomposition test. The entry check accepts K = 5–8. |
| `-u` | off | Enable the `Check75u` variant for K = 5–8. Incompatible with `-f`. |
| `-j` | off | Enter the specialized cell flow with K ≤ 9 and a cut limit of at least 16. This revision’s `If_CutPerformCheckJ` always returns 1. |
| `-M n` | 0 | Set delay-aware cell decomposition to disabled (0) or enabled (1). |

## Pitfalls

- Start with an unmapped GIA without barrier buffers.

- `&if -h` changes the graph. In this revision, `&if -?` reports an unknown option and then prints usage without mapping.
- For `Current AIG has mapping`, run `&st` to remove the previous mapping. For a controlled comparison, start over with `&get` on the same input. Use `&get -s` to import choices from the ordinary network when prompted.
- The help for `-b` and `-i` reports different internal flags. The table follows the actual branches. The meanings of `-l`, `-d`, `-f` and `-u` also differ from [`if`](if.md).
- The effective K range for `-S` and `-J` is 6–15. Truth-table modes support up to 15 inputs. The `-g`, `-x` and `-y` modes rebuild the AIG and can return a graph without a LUT mapping.
- If no LUT library is loaded, `&if` creates a six-input fallback. Otherwise it defaults to the current library. Designs with timing boxes also require a box library.

## Source and further reading

### Following a combinational mapping run

1. **Command and input.** [`&if`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L113) registers [`Abc_CommandAbc9If`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2966-L3264). [`Gia_ManSetIfParsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L61-L96) sets initial values. After parsing, [input checks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3293-L3617) pass the current GIA to [`Gia_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L3146-L3185).
2. **Import.** [`Gia_ManPerformMappingInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L2988-L3059) prepares arrival and required times. [`Gia_ManToIf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L895-L951) creates IF objects, follows `pSibls` links to alternatives and calls [`If_ManCreateChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMan.c#L657-L673) to mark representatives.
3. **Schedule rounds.** In the [mapping step](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L3091-L3125), [`If_ManPerformMappingTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L87-L97) sets up input cuts and reverse topological order. [`If_ManPerformMappingCombTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L126-L186) schedules initial mapping, area flow and exact area recovery. Each call to [`If_ManPerformMappingRoundTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L688-L768) walks the nodes.
4. **Generate cuts.** The default path through [`If_ObjPerformMappingAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L163-L306) calls [`If_CutMergeOrdered`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L290-L349) and [`If_CutFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L146-L188) to combine leaf sets and eliminate dominated cuts. At a representative, [`If_ObjPerformMappingChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L603-L674) pools alternatives and corrects polarity.
5. **Rank cuts.** During [cut evaluation](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L538-L581), [`If_CutDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTime.c#L91-L178) computes arrival time. Area comes from [`If_CutAreaFlow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L927-L952) or [`If_CutAreaDerefed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L1056-L1120). The latter adds and then undoes trial references. [`If_CutSort`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L746-L792) uses [`If_ManSortCompare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L502-L665) to retain priority cuts for this round.
6. **Extract the cover.** At each round’s end, [`If_ManComputeRequired`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTime.c#L341-L444) uses [`If_ManMarkMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifUtil.c#L400-L449) to follow selected cuts backwards from outputs and count references before updating timing requirements. By default [`Gia_ManFromIfLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L2472-L2534) skips unreferenced internal nodes and writes leaves and roots to [`vMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L2618-L2673). The `&ps` command uses [`Gia_ManPrintMappingStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L534-L609) to measure the final mapping.

### Where to check special options

Start with [the initial LUT library](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L55-L62) and [input limits](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/if.h#L52-L55). For architecture-specific options, see [three-LUT topology constraints](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDec16.c#L1995-L2001), [the matching tests](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDec07.c#L1119-L1137) for `-b/-i` and [the specialized check](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDecJ.c#L34-L37) for `-j`.

### Reading the papers alongside the code

- Mishchenko, Cho, Chatterjee and Brayton, [Combinational and Sequential Mapping with Priority Cuts](https://people.eecs.berkeley.edu/~alanmi/publications/2007/iccad07_map.pdf#page=4), ICCAD 2007. Section 4 explains how to bound cut enumeration and change rankings across passes. See the pinned implementation for current tie-breaks and round counts.
- Mishchenko, Chatterjee and Brayton, [Improvements to Technology Mapping for LUT-Based FPGAs](https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf#page=7), IEEE TCAD 2007. Section 5 contrasts area sharing estimates with local exact area. Figures 4 and 5 illustrate how to construct a choice graph.
