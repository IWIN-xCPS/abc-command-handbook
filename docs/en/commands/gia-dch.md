# `&dch`

[简体中文](../../zh/commands/gia-dch.md)

Find equivalent structures in the ABC9 graph (GIA). The default keeps alternatives for mapping. Use `-e` to merge equivalent nodes directly.

![Two equivalent implementations for the mapper](../figures/gia-dch.svg)

## When to use

Run this before [`&if`](gia-if.md) to give the mapper more lookup table (LUT) boundaries to consider. If you are working in the ordinary AIG network and plan to run [`if`](if.md), use [`dch`](dch.md).

## Quick start

Import the network into GIA, keep alternatives, then map to four-input LUTs.

```abc
read examples/pilot.blif
strash
&get
&dch -v
&ps
&if -K 4
&ps
```

Here the final `STATS` line from `&dch -v` reports `Choices = 6`. The first `&ps` also reports `ch = 6`. The second adds a `Mapping` line showing 7 LUTs in 2 levels.

To merge only the nodes that can be proved equivalent, try this separate run.

```abc
read examples/pilot.blif
strash
&get
&ps
&dch -e
&ps
```

Both runs of `&ps` report `and = 20` and `lev = 7` here. Direct merging changes neither size nor depth. The choices above came from the extra synthesis snapshots.

### Controlled comparison

Keep `&if -K 4` fixed and vary the preceding pass. `ch` is the field printed by `&ps` after default `&dch`. Pairs are **LUT count / LUT levels**.

| Design | Direct | `ch` | `&dch` | `&dch -e` |
| --- | --- | --- | --- | --- |
| `pilot` | 7 / 3 | 6 | 7 / 2 | 7 / 3 |
| `shared` | 3 / 1 | 1 | 3 / 1 | 3 / 1 |
| `adder8` | 18 / 6 | 16 | 18 / 6 | 18 / 6 |
| `mux16` | 13 / 4 | 15 | 13 / 3 | 13 / 4 |
| `i10` | 851 / 17 | 754 | 742 / 12 | 794 / 17 |

On `i10`, keeping choices leaves 4251 ANDs versus 2249 after merging. Once mapped, the former uses 52 fewer LUTs and five fewer levels. On `adder8`, 16 choices leave both metrics unchanged. With three-input LUTs on `pilot`, choices trade 8 / 4 for 9 / 3. Decide which resource matters more.

[Glossary](../glossary.md) · [Method and inputs](../experiments.md)

## How it works

### Why keep two versions of one function

Let `x = (a·b)·c` and `y = a·(b·c)`. They agree on every input. If another part of the circuit already produces `a·b`, x can reuse it. If a arrives late, computing `b·c` first can save time.

Suppose each two-input LUT adds one unit of delay and a, b and c arrive at times 2, 0 and 0 respectively.

| Expression | Arrival at the first LUT output | Final arrival |
| --- | --- | --- |
| `(a·b)·c` | `max(2, 0) + 1 = 3` | `max(3, 0) + 1 = 4` |
| `a·(b·c)` | `max(0, 0) + 1 = 1` | `max(2, 1) + 1 = 3` |

With a three-input LUT and just this output to implement, both forms fit in one table and can finish at time 3. This explains why some choices reduce mapped depth and others make no difference. Choice links exist only in the synthesis graph. They add no select input or hardware multiplexer.

### From simulation signatures to proofs

The default flow combines the input graph with snapshots taken after two successive compression stages. ABC aligns corresponding inputs and shares identical subgraphs. It can now compare internal nodes across snapshots in a single sweep.

**Candidate classes.** Simulate the same batch of input vectors at every node. The resulting bit string for a node is its simulation signature. DCH uses the response to all-zero inputs to align polarities before grouping nodes. This revision runs one batch to form classes, then seven more random batches to refine them. `-W` sets the number of words per batch.

For a small illustration, take inputs `000, 001, 101, 111` in that order. Both x and y produce `0001`. So does `h = a·b`. On input `110`, h produces 1 while x and y produce 0. This single counterexample separates h from the group.

**SAT checks.** For candidates that remain distinct after structural simplification, the solver looks for an input that makes the signals disagree. For nonconstant nodes of the same polarity this amounts to checking `x=1, y=0` and `x=0, y=1` separately.

| Result | Effect on choices |
| --- | --- |
| Counterexample (SAT) | Resimulate affected nodes and split classes. The same vector may rule out more pairs. |
| All required directions are unsatisfiable (UNSAT) | Record a proved equivalence. |
| Budget exhausted, result undecided | Skip this merge. Later checks that depend on it may also be skipped. |

### Keeping choices or reducing the graph

The default flow links usable alternatives to a representative. It filters out candidates that already drive ordinary fanouts, would form combinational loops or collapse to the same node during rebuilding. This explains why the number of proofs, the `Choices` count and the eventual LUT savings can all differ. [`&if`](gia-if.md) pools candidate cuts from these implementations before selecting LUT boundaries.

- **Mapping next.** Start with plain `&dch` to leave the retained boundaries available to the mapper. `-m` and `-n` commit to one implementation early, by logic level or by random choice respectively.
- **Removing existing redundancy.** Use `-e` to prove and merge nodes in the current graph without synthesizing snapshots. To compare two entire combinational networks, use [`cec`](cec.md).
- **Managing runtime.** Read `-v` first. If synthesis dominates, try `-f`. If many SAT checks remain undecided, compare a higher `-C` budget. If many checks find counterexamples, a larger `-W` may split classes earlier at the cost of more simulation. Hold K fixed and compare mapped `lut`, `lev` and runtime.

## Options

`&dch [-W n] [-C n] [-S n] [-sptfremngcxyvh]`. Numeric options take nonnegative integers. Each flag except `-h` toggles its setting.

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-e` | off | Prove and merge equivalent nodes in the input graph directly. |
| `-m` | off | After building choices, prefer low-level representatives. |
| `-n` | off | Pick random representatives after building choices. Runs can differ. |
| `-C n` | 1000 | Conflict budget per node check. A higher value lets the SAT solver search longer. |
| `-f` | off | Use a lighter synthesis sequence that skips some transformations. |
| `-v` | off | Report synthesis and proof statistics. The fields depend on the engine. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-s` | on | Toggle `fSynthesis`. The default route always generates snapshots in this revision. See below. |
| `-W n` | 8 | Number of words for initial simulation. Use a positive integer. |
| `-S n` | 5000 | Recycle the solver after both the variable threshold and 100 calls since the last reset are exceeded. Zero disables this check. |
| `-p` | off | Account for power during rewriting in snapshot synthesis. |
| `-t` | on | Resimulate classes in the transitive fanout after a counterexample. |
| `-r` | off | Skip alternatives with redundant structural support. |
| `-g` | off | Use the GIA-based CEC engine to build choices. |
| `-c` | off | Use circuit SAT on the `-g` path. This caps `-C` at 100. |
| `-x` | off | Use `Cec_ComputeChoicesNew` in preference to `-g`. |
| `-y` | off | Use `Cec_ComputeChoicesNew2`. Engine priority is `-x`, `-y`, `-g`, then default DCH. |

## Pitfalls

- `&dch` updates GIA only. Inspect it with `&ps`. If you see `There is no AIG`, import the graph with `&get`. Designs with barrier buffers are rejected.
- `-e` bypasses the branches for `-m`, `-n` and `-g/-x/-y`. With both `-m` and `-n`, random selection wins.
- Although help lists `-s`, `Dar_ManChoiceNew` calls synthesis without testing that flag. Try `-f` to reduce synthesis work.

## Source and further reading

### Following the default call path

1. **Dispatch.** [`&dch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L140) registers [`Abc_CommandAbc9Dch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L3996-L4136). It calls [`Dch_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L45-L60) before parsing options and checking for a graph and barrier buffers.
2. **Snapshots.** [`Gia_ManPerformDch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L639-L663) converts the graph to an AIG for [`Dar_ManChoiceNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L849-L907). [`Dar_NewChoiceSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L632-L680) calls `Dar_NewCompress` and `Dar_NewCompress2` in sequence. [`Gia_ManChoiceMiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaDup.c#L3936-L3969) aligns the inputs of all three graphs. [`Gia_ManToAigSkip`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L365-L395) visits each version’s logic and keeps one output per group of three.
3. **Candidates.** [`Dch_ComputeChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L89-L123) invokes [`Dch_CreateCandEquivClasses`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSim.c#L264-L289). [`Dch_PerformRandomSimulation`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSim.c#L167-L251) computes signatures in topological order, and [`Dch_ClassesPrepare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchClass.c#L336-L429) forms classes. Further passes split them with `Dch_ClassesRefine`.
4. **Proofs.** [`Dch_ManSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSweep.c#L106-L140) calls [`Dch_ManSweepNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSweep.c#L49-L93) to compare a node with its representative. [`Dch_NodesAreEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSat.c#L45-L158) adds logic constraints on demand through [`Dch_CnfNodeAddToSolver`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCnf.c#L287-L322), then calls `sat_solver_solve` on opposing assignments. By default, [`Dch_ManResimulateCex`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSimSat.c#L177-L212) uses a counterexample to split affected classes.
5. **Writeback.** [`Dch_DeriveChoiceAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchChoice.c#L501-L544) calls `Dch_DeriveChoiceAigInt`, which tests each alternative in [`Dch_DeriveChoiceAigNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchChoice.c#L443-L500). [`Gia_ManFromAigChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L151-L199) records the links in `pSibls`. The next `&if` command reads these links in [`Gia_ManToIf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L895-L951).

### Other branches

- With `-e`, the command calls [`Dch_ComputeEquivalences`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L136-L155) directly, uses `Gia_ManReprFromAigRepr` to transfer representatives and then calls [`Gia_ManEquivReduce`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaEquiv.c#L689-L761).
- `-m` and `-n` call {reduce2} after snapshot processing. `-g`, `-x` and `-y` select [`Cec_ComputeChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/cec/cecChoice.c#L385-L433), `Cec_ComputeChoicesNew` and `Cec_ComputeChoicesNew2` respectively. These engines use different simulation and proof settings.

### Reading the papers alongside the code

- Mishchenko et al., [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf#page=4), 2005. Section 5 explains simulation filtering and feedback from SAT counterexamples. See the pinned code above for this revision’s batch sizes and budgets.
- Mishchenko, Chatterjee and Brayton, [Improvements to Technology Mapping for LUT-Based FPGAs](https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf#page=8), IEEE TCAD, 2007. Figures 4 and 5 illustrate how different networks combine into a choice graph and why mapping benefits from retained equivalents.
