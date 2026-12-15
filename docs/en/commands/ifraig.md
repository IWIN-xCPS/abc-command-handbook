# `ifraig`

[简体中文](../../zh/commands/ifraig.md)

Use simulation to propose equivalent nodes in a structurally hashed AIG, then use SAT to prove which signals can merge.

![Equal simulation patterns → SAT searches for a mismatch → Split on a witness · With a = 0, a∧(b∨c) and a∧b agree. Input 101 separates them. Merging requires proof that no such difference exists.](../figures/ifraig.svg)

## When to use

Try `ifraig` if different structures still compute the same function after [`strash`](strash.md). For a direct comparison of two combinational designs, use [`cec`](cec.md). The `ifraig` command replaces the current network with the reduced graph.

## Quick start

```abc
read examples/lab/adder8.blif
strash
print_stats
ifraig -P 3 -C 100 -L 8
print_stats
```

The adder has 9 outputs. Check groups of 3 outputs, limiting the nodes examined to level 8. Both statistics show 72 ANDs and 18 levels. This run found no net savings.

```abc
read examples/pilot.blif
strash
balance
miter examples/pilot.blif
print_stats
ifraig -C 100 -v
print_stats
sat
```

The second run processes a purpose-built comparison circuit as a whole. `miter` compares the balanced network with the original file and outputs 1 if any corresponding outputs disagree. Here 32 ANDs and 10 levels become 0 ANDs and 0 levels. The final `sat` reports `UNSATISFIABLE`, so the reduced mismatch output cannot be 1.

## How it works

### Use counterexamples to test a conjecture

Let `u = a ∧ (b ∨ c)` and `v = (a ∧ b) ∨ (a ∧ c)`. Different root fanins prevent structural hashing from merging them directly. Simulation records each node’s responses to a common batch of inputs and groups signals that might be equal or complementary.

With only samples where `a = 0`, all of `u`, `v` and `w = a ∧ b` read as 0. A solver finding `(a,b,c) = (1,0,1)` can separate `w` from that group and reuse the counterexample to resimulate other nodes. For `u` and `v`, ruling out both directions of disagreement justifies using a common representative. If the budget expires without a proof, their implementations stay separate.

### Which comparisons partitioning changes

`-P 0` runs Ivy on the whole graph. A positive `-P` groups outputs, runs `Fra_FraigChoice` on each group’s logic cones and transfers proven representative relations back to the original graph. Nodes that never occur in the same partition may miss a direct comparison.

## Options

`ifraig [-P n] [-C n] [-L n] [-spvh]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-P` | 0 | Output partition size. Zero uses whole-graph Ivy. A positive value selects the partitioned implementation. |
| `-C` | 100 | SAT conflict budget for node comparisons. Accepts nonnegative integers. |
| `-L` | 0 | In partitioned mode, bound the node levels checked. Zero sets no limit. |
| `-s` | On | On the whole graph, include sparse functions that simulate like constants. |
| `-p` | Off | On the whole graph, also attempt to prove the miter outputs. |
| `-v` | Off | Print progress or statistics from the active backend. |
| `-h` | — | Show usage. |

Only the partitioned path receives `-L`. Only whole-graph Ivy receives `-s` and `-p`. The parser accepts combinations even when the selected backend receives only a subset.

## Pitfalls

- A graph with `and = 0` may also be a direct input or constant 1. Check a solver result to establish that a miter is always 0.
- `Proof` counts local proofs. For an equivalence verdict about the original designs, retain both inputs and run [`cec`](cec.md) independently.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L102)
- [Abc_CommandIFraig routes parameters by partition size](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSweep.c#L503-L609)
- [Abc_NtkIvyFraig configures whole-graph processing](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIvy.c#L460-L489)
- [Ivy_FraigPerform organizes simulation and sweeping](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L451-L466)
- [Ivy_FraigSweep rebuilds the network and optionally processes the miter](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L1968-L1997)
- [Class representatives, merging and counterexample resimulation](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L2032-L2066)
- [SAT budgets and mismatch queries in Ivy_FraigNodesAreEquiv](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/ivy/ivyFraig.c#L2099-L2202)
- [Abc_NtkDarFraigPart configures partitioning](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L1685-L1696)
- [Aig_ManFraigPartitioned groups outputs and transfers representatives](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/aig/aigPart.c#L1379-L1433)
- Algorithmic background in [FRAIGs: A Unifying Representation for Logic Synthesis and Verification](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_fraigs.pdf).
