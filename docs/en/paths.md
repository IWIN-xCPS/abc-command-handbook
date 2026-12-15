# Learning paths

[简体中文](../zh/paths.md)

How does a circuit file become a logic graph, and how can its longest path shrink from seven levels to four? Begin with sections 1 and 3. For FPGA mapping, jump to section 6. To follow a counterexample, try sections 8 and 9.

Each section includes commands and a guide to the output. For hands-on practice, start each section in a fresh ABC session in the examples package root. Section 2 writes `balanced.blif` and may overwrite an existing file.

## 1　Load a circuit and locate the longest path

```abc
read examples/pilot.blif
print_stats
strash
print_stats
print_io
print_level -o
```

[`read`](commands/read.md) selects a reader by file extension. In the first [`print_stats`](commands/print_stats.md) report, `i/o = 10/3` and `lat = 0` mean ten inputs, three outputs and no registers. [`strash`](commands/strash.md) decomposes local functions into two-input ANDs and complemented edges, yielding an AND-inverter graph (AIG). The counts `nd = 14` and `and = 20` measure different objects, so subtracting them would give a misleading estimate of savings.

The last two commands report port names with [`print_io`](commands/print_io.md) and output levels with [`print_level -o`](commands/print_level.md). Match the indices in `0=match`, `1=mux` and `2=parity` to `0=7 1=5 2=4`. The deepest output is `match` at level 7. That gives you a path to shorten.

## 2　Hand a result to another tool

```abc
read examples/pilot.blif
strash
balance
write_blif balanced.blif
cec examples/pilot.blif balanced.blif
```

[`write_blif`](commands/write_blif.md) saves a text netlist. The final [`cec`](commands/cec.md) compares the original file with the exported file, so the check includes the export step. Expect `Networks are equivalent`. Choose a format based on what the next tool needs.

| Goal | How to proceed | Check after reloading |
| --- | --- | --- |
| Inspect logic tables | Read `balanced.blif` with [`read_blif`](commands/read_blif.md) | Check port and register counts, then functionality |
| Exchange a compact AIG | Use `-s` with [`write_aiger`](commands/write_aiger.md) to include symbols, then load with [`read_aiger`](commands/read_aiger.md) | Symbols allow matching by name. Check register initial values too |
| Exchange structural Verilog | Export with [`write_verilog`](commands/write_verilog.md) and read with [`read_verilog`](commands/read_verilog.md) | Start with `examples/flows/and.v` and check that the syntax fits ABC’s supported subset |

## 3　Reduce combinational depth or size

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

On `pilot`, [`balance`](commands/balance.md) cuts the longest path from seven levels to four while retaining 20 ANDs. The final [`cec`](commands/cec.md) compares the current network with the original file. `Networks are equivalent.` means their outputs agree for every input. To explore size reduction, reload the same input and run `strash` for each trial. Change one optimization at a time and track both `and` and `lev`.

| Question | Commands | What to look for |
| --- | --- | --- |
| Are there redundant buffers or dangling nodes? | [`sweep`](commands/sweep.md), [`cleanup`](commands/cleanup.md) | Clean logic networks before `strash`. On an AIG, `cleanup` may also change ports and names |
| Can a local function use fewer nodes? | [`rewrite`](commands/rewrite.md), [`drw`](commands/drw.md) | Check `Gain`. A single rewrite can save several nodes |
| Can the logic be factored differently? | [`refactor`](commands/refactor.md), [`drf`](commands/drf.md) | Compare gain and depth. Here `drf -z -v` makes eight replacements and keeps the AND count unchanged while reducing depth to four |
| Does a nearby signal already compute what I need? | [`resub`](commands/resub.md) | The example starts with `balance -d` to allow duplication. Separate direct reuse from solutions requiring a few new nodes |
| Are structurally different signals equivalent? | [`fraig`](commands/fraig.md), [`ifraig`](commands/ifraig.md) | Simulation suggests candidates and SAT checks them. Measure both sizes as AIGs |
| How do several passes interact? | [`dc2`](commands/dc2.md) | Follow `dc2 -v` through each round. A later pass may recover depth lost in an earlier step |

## 4　Try a sequence of optimizations

`resyn2` is shorthand for a sequence of commands. Enter `source abc.rc` at the ABC prompt before trying this example.

```abc
alias resyn2
read examples/pilot.blif
strash
print_stats
resyn2
print_stats
cec examples/pilot.blif
```

The first line only queries the loaded alias. In the matching `abc.rc`, [`resyn2`](commands/resyn2.md) expands to ten passes. Here the count falls from 20 ANDs in seven levels to 19 in four levels and the equivalence check passes. If the first line does not display an expansion beginning with `b; rw; rf;`, run `source abc.rc` at the ABC prompt and retry from the first line.

Start each trial from the same `strash` result. The six passes of [`resyn`](commands/resyn.md) give 20 ANDs in four levels. [`compress2`](commands/compress2.md) relaxes the level constraints and yields 19 ANDs in five levels, missing a four-level budget. To explore the effects of adding resubstitution, set up a new baseline with the eight-bit adder on the [`resyn2rs`](commands/resyn2rs.md) page.

## 5　Keep the ordinary network and GIA separate

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
&b
&ps -x
print_stats
&put
print_io
print_stats
```

This example uses both the ordinary network and the GIA workspace. [`&get`](commands/gia-get.md) converts the ordinary network into the compact graph workspace, GIA. Here `-n` retains port names. [`&b`](commands/gia-b.md) balances the GIA. [`&put`](commands/gia-put.md) transfers the result back and replaces the ordinary network. Check the three output names in `print_io` and look for `and = 20` and `lev = 5` in `print_stats`.

The two [`&ps -x`](commands/gia-ps.md) reports show GIA depth dropping from seven to five. The next `print_stats` still shows seven because it reads the ordinary network. The two reports agree after `&put`. Try [`&dc2`](commands/gia-dc2.md) for several optimization passes in the GIA. For direct GIA file exchange, [`&write`](commands/gia-write.md) and [`&read`](commands/gia-read.md) use AIGER by default.

## 6　Select lookup tables for an FPGA

```abc
read examples/pilot.blif
strash
&get
&dch
&if -K 4
&ps
```

With `-K 4` each lookup table (LUT) can have up to four inputs. [`&dch`](commands/gia-dch.md) keeps alternative structures for equivalent functions and [`&if`](commands/gia-if.md) selects a LUT cover. The `&ps` report has two `lev` fields. The first gives the AIG depth of five. Read the `Mapping` line for the LUT implementation, seven LUTs in two levels. Start over and omit `&dch` to get seven LUTs in three levels. Only the first solution meets a two-level depth limit.

In the ordinary workspace, compare `if -K 4` using [`if`](commands/if.md) alone with the same command after [`dch`](commands/dch.md). The mapped `nd` counts LUT nodes and `lev` counts LUT levels. First check that the target device supports the selected input width.

## 7　Estimate standard-cell area and delay

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
print_gates
```

[`read_genlib`](commands/read_genlib.md) loads the teaching library and [`map`](commands/map.md) implements logic with its cells. Read `area = 20.00` and `delay = 4.90` in `print_stats`, then trace the cost in `print_gates`. Three `AND3` cells at area 2 each contribute 6. Switching to `map -a` keeps area at 20.00 and raises delay to 5.00. Both readings depend on the library model.

To return to a logic network, [`unmap`](commands/unmap.md) removes the cell bindings. Run `strash` to start optimizing again. To map a GIA with the same library, follow `strash` with `&get -n`, [`&nf`](commands/gia-nf.md) and `&put`, then inspect `print_stats`.

## 8　Find an input that distinguishes two circuits

```abc
miter examples/flows/and.blif examples/flows/or.blif
print_stats
sat
```

[`miter`](commands/miter.md) connects both designs to common inputs and flags a difference with a high output. [`sat`](commands/sat.md) reports `SATISFIABLE`. Try `a=1, b=0`. AND returns 0 and OR returns 1, so the difference output is 1. Change the first line to `miter -i examples/flows/and.blif examples/flows/or.blif` to ask whether AND can be true while OR is false. The result becomes `UNSATISFIABLE`. That one-way implication still allows differences on other inputs.

For a direct combinational equivalence check, use `cec` to match by name or [`&cec`](commands/gia-cec.md) to match by position. Verify both interfaces before interpreting a counterexample. To let the solver try simplification as well, use [`prove`](commands/prove.md) on a single output. For an external solver, export the query with [`write_cnf`](commands/write_cnf.md) and record what a high output means.

## 9　Count the frames checked on a registered design

```abc
read examples/flows/bug.blif
strash
bmc -F 3
print_status
```

[`bmc`](commands/bmc.md) unrolls frames 0, 1 and 2. The pipeline starts at `00`. Holding `en=1` for two cycles takes it to `10` and then `11`, raising the bad output for the first time in frame 2. The final [`print_status`](commands/print_status.md) reports `Status = 0` and `Frame = 2` for this counterexample. With `bmc -F 2 -v` only frames 0 and 1 are checked, leaving `Status = -1` for an undecided result. Trust the detailed frame log here because the closing summary overcounts by one in this revision.

To prove safety for every cycle, follow the interlock example under [`pdr`](commands/pdr.md) and look for `Property proved.` and `Status = 1`. To compare the outputs of two registered designs cycle by cycle from their initial states, use [`dsec`](commands/dsec.md). See the [glossary](glossary.md) for terminology.
