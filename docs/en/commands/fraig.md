# `fraig`

[简体中文](../../zh/commands/fraig.md)

Apply the original FRAIG algorithm to a logic network or AIG, using simulation and SAT to return a functionally reduced AIG.

![u = (a∧b) ∨ (a∧¬b) → SAT checks u ≠ a → UNSAT allows sharing a · Simulation suggests that u and a agree. A proof rules out a difference on every input, even though the nodes look different.](../figures/fraig.svg)

## When to use

Use `fraig` (alias `f`) to reproduce older scripts or study structural choices. **This version’s help warns of a known bug that can turn an unsatisfiable miter into a satisfiable one.** Prefer [`ifraig`](ifraig.md) for new flows and retain the original inputs for an independent [`cec`](cec.md) check.

## Quick start

```abc
read examples/pilot.blif
print_stats
fraig -R 512 -D 512 -C 20
print_stats
```

This run lowers simulation and solver budgets. The command automatically hashes the logic network. The initial `nd = 14` counts logic nodes. The final `and = 20` counts two-input ANDs. To compare like with like, run [`strash`](strash.md) separately for an AIG baseline.

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
print_stats
fraig -v
print_stats
sat
```

Build a `miter` comparing the balanced network with the original file. It outputs 1 on any difference between corresponding outputs. This run drops from 32 ANDs to 0, then `sat` reports `UNSATISFIABLE`. That result checks the reduced circuit. The upstream warning still applies.

## How it works

### From structural to functional matching

A pair of fanins with polarities first serves as a key for structural lookup. When that misses, simulation results suggest functional matches. For instance, the root of `(a ∧ b) ∨ (a ∧ ¬b)` differs structurally from input `a`. Factoring gives `a ∧ (b ∨ ¬b) = a`. If simulation groups them together, SAT can try to rule out any input making them differ.

`-R` sets the initial random sample count. When SAT finds a counterexample, dynamic storage can take new distinguishing patterns to prevent similar false matches later. Raising `-D` increases that capacity. Raising `-C` allows more search for an individual SAT problem.

### When to retain both implementations

If a mapper will consider cuts across alternative structures, `-c` can preserve equivalent implementations as choices. The node count may then include alternatives. Some subsequent optimizations require a plain AIG, so check their input requirements.

## Options

`fraig [-R n] [-D n] [-C n] [-rscptvaeh]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-R` | 2048 | Random simulation patterns, clamped internally to 128–32768. |
| `-D` | 2048 | Dynamic simulation pattern capacity, clamped internally to 128–32768. |
| `-C` | 100 | Backtrack budget per SAT problem. The command line accepts nonnegative values only. |
| `-r` | On | Enable functional reduction. Disabling it sets both pattern budgets to 128. |
| `-s` | On | Also check sparse functions that simulate like constants. |
| `-c` | Off | Retain alternative implementations of a function as structural choices. |
| `-p` | Off | Attempt to prove miter outputs. |
| `-t` | Off | Time partitioned reduction and return a copy of the input network. |
| `-v` | Off | Print simulation and solver statistics. |
| `-a` | Off | Visit all nodes. The default traverses from outputs in depth-first order. |
| `-e` | Off | Use external don’t-cares (EXDC). A missing EXDC triggers a warning and fallback. |
| `-h` | — | Show usage. |

The usage synopsis omits `-e` even though the parser accepts it. The implementation assumes all primary outputs share the same external don’t-care condition and uses the first output of the EXDC network. Enable it only when this assumption holds.

## Pitfalls

- `-t` discards the temporary partition results. For a partitioned reduction that retains the resulting AIG, see [`ifraig -P`](ifraig.md).
- Help can display an internal unlimited backtrack setting, but the parser rejects `-C -1`. Budget exhaustion and local `Proof` counts cannot establish a whole-circuit verdict.

## Source and further reading

- [Short alias f](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L35)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L105)
- [Abc_CommandFraig options, input conversion and known-bug warning](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L822-L989)
- [Fraig_ManCreate bounds simulation storage](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fraig/fraigMan.c#L181-L222)
- [Reduction in Abc_NtkFraig and Abc_NtkToFraig](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcFraig.c#L58-L149)
- [Structural hashing, functional lookup and SAT tests](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fraig/fraigCanon.c#L134-L208)
- [Shared EXDC output assumption](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcFraig.c#L155-L197)
- [Abc_NtkFraigPartitionedTime times and discards partition results](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPart.c#L1168-L1205)
- Algorithmic background in [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf).
