# `dch`

[简体中文](../../zh/commands/dch.md)

Keep several implementations of the same logic function in the current AIG so the mapper can choose among them.

![Choices save one level on mux16 with four-input LUTs](../figures/dch.svg)

## When to use

Try `dch` before [`if`](if.md) when a single rewrite might discard a useful structure. The current network must be a structurally hashed AND-inverter graph (AIG). Run [`strash`](strash.md) first. For a graph imported with `&get`, see [`&dch`](gia-dch.md).

## Quick start

Build choices, then map to lookup tables (LUTs) with up to four inputs.

```abc
read examples/pilot.blif
strash
dch -v
print_stats
if -K 4
print_stats
```

Read `Choices` on the final `STATS` line of `dch -v`. Earlier lines show intermediate counts. This example yields 6 choices. The mapped network has 7 logic nodes (`nd`) at depth 2 (`lev`).

Map the same input directly as a baseline.

```abc
read examples/pilot.blif
strash
if -K 4
print_stats
```

Direct mapping produces 7 nodes at depth 3. Here choices save one level at the same node count. Other designs may see no improvement.

### Controlled comparison

Both sides report **mapped nodes / LUT levels**. Take `choice` from `print_stats` immediately after `dch`, before mapping.

| Design | `if -K 4` | `choice` | `dch` → `if -K 4` |
| --- | --- | --- | --- |
| `pilot` | 7 / 3 | 6 | 7 / 2 |
| `shared` | 3 / 1 | 1 | 3 / 1 |
| `adder8` | 18 / 6 | 16 | 18 / 6 |
| `mux16` | 13 / 4 | 15 | 13 / 3 |
| `i10` | 862 / 17 | 602 | 753 / 12 |

On `mux16` the intermediate graph grows from 45 ANDs to 90. Mapping still uses 13 nodes and saves one level, while input connections (`edge`) rise from 45 to 50. The 16 choices on `adder8` change neither count nor depth. When depths tie, check connections before keeping the extra step.

Start ABC at the handbook root with `abc.rc` loaded. Run `read examples/lab/mux16.blif; strash; dch; print_stats; if -K 4; print_stats; cec examples/lab/mux16.blif`. Use a fresh session for each comparison. For direct mapping remove `dch; print_stats;` and keep the final statistics. The final `cec` checks equivalence against the input.

Find `pilot` in `examples/` and the other three BLIF designs in `examples/lab/`. The external `i10` input is not bundled. See [inputs and reproduction](../experiments.md).

## How it works

For example, `a·(b+c)` and `a·b+a·c` compute the same function. They may share different nodes with the surrounding circuit and offer different places to draw LUT boundaries.

By default, ABC combines the input graph with snapshots taken after two compression stages. Simulation groups nodes that might agree. A Boolean satisfiability (SAT) solver then looks for an input that makes them disagree. Counterexamples split groups. Proven equivalents can become choices. ABC replaces the current network with the resulting AIG.

### Form candidates with four input patterns

Take `x = a·(b+c)`, `y = a·b+a·c` and a misleading candidate `z = a·c`. Apply `000, 010, 101, 111` in `abc` order. Each node produces `0011`. This sequence is its simulation signature. Now try `110`. Both x and y produce 1 while z gives 0. One counterexample separates z from the class.

The default DCH engine groups nodes by random simulation, then refines the groups over seven more random rounds. For remaining same-phase nonconstant candidates, SAT tries to make one node 1 and the other 0, then checks the reverse direction. A counterexample drives resimulation and splits classes. The solver records equivalence only after ruling out every necessary mismatch. If the `-C` budget expires with no decision, it skips that merge.

### Filter the proven alternatives

If y depends on x, treating y as an alternative for x can introduce a combinational loop. Reconstruction also filters inappropriate fanouts and structures that have already collapsed together. The final `Choices` count reflects the alternatives that survive. The mapper picks among them without adding control ports to the circuit. In the example, x can reuse an existing `b+c`. If both `a·b` and `a·c` already exist, y may cost less.

### Decide whether to keep this step

- Compare nodes and levels after [`if`](if.md) with the same input and `-K`. The intermediate graph with alternatives often grows. For standard cells, compare area and delay after [`map`](map.md).
- If synthesis takes most of the time, try `-f`. For many undecided checks, increase `-C`. For many counterexamples, try a larger `-W` to simulate more before SAT.
- Ordinary `dch` returns an AIG with alternatives. If [`&if`](gia-if.md) comes next, pass the choices explicitly using [`&get -s`](gia-get.md). For an existing GIA use [`&dch`](gia-dch.md) directly. Its `-e` mode also supports reducing the current graph in place.

## Options

`dch [-W n] [-C n] [-S n] [-sptgcfrxvh]`. Numeric options take nonnegative integers. Each flag except `-h` toggles its setting.

### Common options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-C n` | 1000 | Conflict budget per node check. A higher value lets the SAT solver search longer. |
| `-f` | off | Use a lighter synthesis sequence that skips some transformations. |
| `-v` | off | Report synthesis and proof statistics. The fields depend on the engine. |
| `-h` | — | Print usage. |

### Advanced options

| Option | Initial value | Effect |
| --- | --- | --- |
| `-s` | on | Control synthesis of three snapshots. Leave this enabled in this revision. See below. |
| `-W n` | 8 | Number of words for initial simulation. Use a positive integer. |
| `-S n` | 5000 | Recycle the solver after both the variable threshold and 100 calls since the last reset are exceeded. Zero disables this check. |
| `-p` | off | Account for power during rewriting in snapshot synthesis. |
| `-t` | on | Resimulate classes in the transitive fanout after a counterexample. |
| `-r` | off | Skip alternatives with redundant structural support. |
| `-g` | off | Use the GIA-based CEC engine to build choices. |
| `-c` | off | Use circuit SAT on the `-g` path. This caps `-C` at 100. |
| `-x` | off | Use `Cec_ComputeChoicesNew` in preference to `-g`. |

## Pitfalls

- Avoid `dch -s` as a shortcut. It disables snapshot generation, yet the default converter still takes every third output. This can trigger an assertion or lose outputs. Use `-f` for lighter synthesis.
- `-W`, `-S`, `-t` and `-r` apply to the default DCH engine. The proof engines selected by `-g` and `-x` use different settings.
- This command searches for equivalent nodes within a design. To compare two entire combinational circuits, use [`cec`](cec.md).

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L101) · `abcSweep.c`
- [Entry point, options and input checks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L372-L489) · `abcSweep.c`
- [Snapshot switch and engine selection](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1880-L1919) · `abcDar.c`
- [Output stride in the converter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAig.c#L365-L395) · `giaAig.c`
- [Combining three snapshots](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/dar/darScript.c#L632-L680) · `darScript.c`
- [Default DCH settings](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L45-L60) · `dchCore.c`
- [Building choices versus proving equivalences](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchCore.c#L89-L155) · `dchCore.c`
- [SAT timeout, proof and counterexample](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSweep.c#L73-L92) · `dchSweep.c`
- [When the SAT solver is recycled](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSat.c#L57-L67) · `dchSat.c`
- [Alternative proof engines and conflict limits](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/cec/cecChoice.c#L385-L433) · `cecChoice.c`
- [`Dch_CreateCandEquivClasses`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSim.c#L264-L289) Form and refine simulation classes.
- [`Dch_NodesAreEquiv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchSat.c#L45-L158) Test mismatches in both directions with phase adjustment.
- [`Dch_DeriveChoiceAigNode`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/dch/dchChoice.c#L443-L500) Check dependencies and exclude combinational loops.
- [`Abc_NtkFromDarChoices`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1395-L1450) Return choices to the ordinary network.

Section 5 of [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf#page=4) discusses retaining structural choices during synthesis.
