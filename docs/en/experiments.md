# Controlled experiments

[简体中文](../zh/experiments.md)

What changes when you try a different command on the same circuit? Start with `shared` and see how `rewrite` reduces five AND nodes to three. Switch circuits to see whether the same optimization helps there.

## Pick a question

For a reduction in node count, start with [`rewrite`](commands/rewrite.md) on `shared`. To select a four-input LUT implementation, compare [`if`](commands/if.md) and [`&if`](commands/gia-if.md). To see whether saving area can increase delay, read both estimates from [`map`](commands/map.md). When debugging a counterexample, first check how [`cec`](commands/cec.md) matches ports, then identify the precise question asked by [`sat`](commands/sat.md) or [`pdr`](commands/pdr.md). New users can start with the [learning paths](paths.md).

## Try it yourself

Try rewriting `shared`. If you save two AND nodes, will the longest path get shorter too?

```abc
source abc.rc
read examples/lab/shared.blif
strash
print_stats
rewrite -v
print_stats
cec examples/lab/shared.blif
```

Confirm the baseline of five ANDs and two levels, then read `Total subgraphs = 15`, `Nodes rewritten = 1` and `Gain = 2`. The command considered 15 subgraphs and rewrote one node, leaving three ANDs at the same depth of two. Check the final equivalence verdict too.

## Read node savings and depth separately

**Balancing and rewriting.** Structural hashing on `i10` gives 2675 ANDs in 50 levels. [`balance`](commands/balance.md) gives 2396 ANDs in 37 levels. Allowing duplication with `balance -d` gives 3153 ANDs in 36 levels. At a limit of 37 levels, default balancing already meets the target and uses 757 fewer ANDs than the duplication run.

**Script controls.** In both [`resyn2`](commands/resyn2.md) records, `trace` and `nozero`, step zero is `strash`. Only passes 6, 8 and 9 differ in whether they allow zero-gain changes. The final `i10` counts are 1829 and 1921 ANDs at the same depth of 32. The difference of 92 measures the combined effect of the three settings. Scan for the first differing intermediate count to see when the two trajectories diverge.

## Compare mappings for the same target

Keep `i10` and four-input LUTs fixed. Each cell gives **LUT count / LUT levels**. Read across a row first, then compare the two workspaces and mappers.

| Workspace and mapper | Direct | Area first with `-a` | With structural choices |
| --- | --- | --- | --- |
| Ordinary network `if` | 862 / 17 | 842 / 26 | 753 / 12 |
| GIA `&if` | 851 / 17 | 831 / 26 | 742 / 12 |

Use [`dch`](commands/dch.md) to generate choices on the ordinary network and [`&dch`](commands/gia-dch.md) on the GIA. Both direct runs save 20 LUTs under the area objective at the cost of nine extra levels. Both area-first runs exceed a 17-level limit. Read `nd` and `lev` after ordinary mapping. On a GIA, read `lut` and `lev` on the `Mapping` line. The underlying AIG has a separate `lev` field.

**Standard cells.** On `mux16`, changing from `map` to `map -a` with the teaching library lowers area from 42.50 to 38.50 and increases delay from 5.70 to 6.00. Depth falls from seven levels to four, but cell and pin delays also contribute. Compare these estimates under the same library model.

## Distinguish three verification questions

**Are the designs equivalent?** Ordinary networks are checked by name against the original file. The GIA runs use [`&put`](commands/gia-put.md) followed by `cec -n`, checking the converted logic under the assumption that port order is preserved. Two of the three mismatches compare AND with OR using different proof settings. The third pairs `left` and `swapped` by position. Both implement `a ∧ ¬b` but declare the inputs in opposite order. Positional input `1 0` gives 1 and 0 respectively. Matching by name gives equivalence.

**Can a specified output be high?** The AND, XOR and difference queries are satisfiable. Constant zero and a violation of the one-way implication are unsatisfiable. Inspect the script for the case called `identical`. The actual command, `miter -i and.blif or.blif`, asks only whether AND can be true while OR is false. Ruling that out still allows the gates to differ on other inputs.

**Can the initial state reach a bad state?** On `bug.blif`, [`bmc`](commands/bmc.md) with `-F 2` checks only frames 0 and 1 and returns `Status = -1`. With `-F 3` it checks one more frame and matches `pdr` in finding a counterexample in frame 2, with `Status = 0`. On `safe.blif`, `pdr` reports `Property proved.` and `Status = 1`. Keep a bounded search with no witness separate from a proof for all cycles.

## Trace a table entry to the log

All four files are under `data/evidence/`. The 205 data rows of `measurements.csv` include ten traces of 11 rows each and 95 individual measurements. The 64 rows of `tutorials.csv` each describe one run. Within a dataset, match `design` and `case` to the corresponding JSON record to find `script`, `output` and `verdict`. The file `experiments.json` also stores SHA-256 hashes of its inputs.

An empty field means the metric was absent. Timings can vary across machines and runs. Before adopting a flow, compare the same objectives on your own designs. See the [glossary](glossary.md) for common terms.

## What each dataset covers

| Record | Runs | Comparisons |
| --- | --- | --- |
| `experiments.json` | 105 | Five combinational designs, each with 10 AIG optimization runs and 10 GIA mapping runs, plus five `cec` checks on four two-input designs |
| `tutorials.json` | 64 | The same five designs, each with four balancing runs, five ordinary-network LUT mappings and two standard-cell mappings, plus five SAT and four sequential checks |

The `pilot` design includes an AND chain, a multiplexer and parity logic. The `shared` circuit exposes reusable subexpressions. The `adder8` example is an eight-bit ripple-carry adder, `mux16` is a 16-to-1 multiplexer and `i10` is a larger upstream design. Each dataset runs its own baselines, so the 169 runs include repeated measurements of the same circuit.

**Using the raw logs.** Each JSON `script` retains the short filenames used during capture, such as `read shared.blif`. For a verbatim replay, put `abc.rc` and the specific inputs side by side in a fresh directory. To run in the handbook folder, substitute the paths below. The offline reader makes these substitutions when you copy the experiment code.

| File named in the script | Source |
| --- | --- |
| `pilot.blif` | `examples/pilot.blif` |
| `shared.blif`, `adder8.blif`, `mux16.blif`, `and2.blif`, `or2.blif`, `left.blif`, `swapped.blif` | `examples/lab/` |
| `and.blif`, `or.blif`, `safe.blif`, `bug.blif` | `examples/flows/` |
| `teaching.genlib` | `examples/mapping/` |
| `i10.aig` | [i10.aig](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/i10.aig) at the root of the pinned ABC source tree |
