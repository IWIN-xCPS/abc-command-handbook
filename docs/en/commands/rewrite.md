# `rewrite`

[简体中文](../../zh/commands/rewrite.md)

Replace small regions of an AIG with equivalent circuits from a precomputed library, aiming to reduce the AND count across the whole network.

![Reusing two ANDs saves two nodes](../figures/rewrite.svg)

## When to use

[`strash`](strash.md) merges identical structures. Equivalent logic can still have different structures. Try `rewrite` on a structurally hashed AIG with no choice nodes. With `abc.rc` loaded, `rw` expands to `rewrite` and `rwz` to `rewrite -z`.

## Quick start

```abc
read examples/pilot.blif
strash
print_stats
rewrite -v
print_stats
```

`Nodes rewritten` counts nodes where a replacement was made. `Gain` reports the total number of nodes saved. One rewrite may save several nodes. Compare `and` and `lev` before and after to check size and depth.

Now allow zero-gain moves, then use [`balance`](balance.md) to regroup the ANDs. The intermediate statistics separate the effects of the two passes.

```abc
read examples/pilot.blif
strash
rewrite -z -v
print_stats
balance
print_stats
```

**Measured on the example.** Plain rewriting leaves 20 ANDs and 7 levels. `rewrite -z` reduces depth to 6, then `balance` brings it to 4, all at 20 ANDs. A `Gain` of zero here refers only to the node count.

### Controlled comparison

Each column starts from the same `strash` result. Read **AND count / AIG levels**. The last column allows zero-gain changes before balancing.

| Design | `strash` | `rewrite` | `rewrite -z` | `-z` + `balance` |
| --- | --- | --- | --- | --- |
| `pilot` | 20 / 7 | 20 / 7 | 20 / 6 | 20 / 4 |
| `shared` | 5 / 2 | 3 / 2 | 3 / 2 | 3 / 2 |
| `adder8` | 72 / 18 | 65 / 18 | 65 / 18 | 65 / 18 |
| `mux16` | 45 / 8 | 45 / 8 | 45 / 8 | 45 / 8 |
| `i10` | 2675 / 50 | 2117 / 47 | 2074 / 48 | 2038 / 34 |

The three-output example is `shared.blif`. With `rewrite -v`, one rewrite cuts five ANDs to three at unchanged depth. On `i10`, allowing zero gain saves 43 more ANDs than plain rewriting but costs one level. For a depth target, try a following `balance` and compare with 2396 / 37 from balancing alone.

[Glossary](../glossary.md) · [Method and inputs](../experiments.md)

## How it works

### Why the other outputs matter

Suppose four inputs `a, b, c, d` all arrive at level 0. A circuit has three outputs. The first is driven by the root `r = (a ∧ b) ∧ (c ∧ d)`. The other two need `u = a ∧ c` and `v = b ∧ d`.

Replace the first output with `u ∧ v`. It still goes high only when all four inputs are high. Draw either implementation of the first output in isolation and it takes three ANDs. **Put the other outputs back in the drawing and the whole circuit can shrink from five ANDs to three.** To understand the decision, check the function, the cost of sharing and the allowed depth separately.

### Step 1. Check the function at a four-signal boundary

Walk upstream from `r` and choose a set of nodes that intersects every path from an input to `r`. This set is a *cut*. Its nodes are the *leaves*. Treat them as inputs to the local circuit. You can now reason about `r` without expanding the logic feeding the leaves, which can themselves be internal signals.

Here `{a, b, c, d}` forms a four-leaf cut. Each leaf feeds both the old tree and one of `u` or `v`. Each therefore has two fanouts and passes this revision's single-fanout filter. Removing the two side outputs changes both the opportunity for sharing and the result of that filter.

Four binary inputs give `2⁴ = 16` combinations, each contributing one output bit. Number the bits by `a + 2b + 4c + 8d`, starting at bit 0 for the all-zero input. The old and new roots are high only at bit 15. Both truth tables are `0x8000`. Agreement on every leaf assignment preserves this output regardless of which assignments the upstream circuit can produce.

### Step 2. Find structures for that truth table

There are `2¹⁶ = 65,536` Boolean functions on four variables. Allow **input negation, input permutation and output negation**, and the functions fall into 222 NPN equivalence classes. ABC looks up the class, input order and polarity flags in precomputed tables, then retrieves candidate subgraphs for that class. Reconnecting a candidate requires restoring the recorded order and polarities. Two signals in the same class need not be interchangeable as wired.

For `0x8000`, negating all four inputs gives the canonical representative `0x0001`, high only at bit 0. The library contains several pairings for this representative. After restoring the input polarities, two pairings yield `(a ∧ b) ∧ (c ∧ d)` and `(a ∧ c) ∧ (b ∧ d)`. Which one to use depends on the signals already computed in the network.

### Step 3. Calculate the net gain by hand

Let `x = a ∧ b` and `y = c ∧ d`. Assume that only `r` needs `x` and `y`, and that no node yet computes `u ∧ v`.

1. **Count what can disappear.** Temporarily remove the old root's references to its inputs. The reference counts of `x` and `y` both drop to zero. Counting `r` as well gives three removable ANDs. ABC computes a maximum fanout-free cone (MFFC) bounded by the cut leaves, the logic that would lose all its uses if the root were replaced. It then restores the references.
2. **Count what the replacement costs.** Look up each candidate AND in the AIG hash table. Both `u` and `v` survive outside the cone, so only `u ∧ v` costs a new node. If the candidate uses a node just marked as removable, charge it back to the candidate to avoid counting the saving twice.
3. **Check the whole graph.** The estimated `gain = removable nodes − candidate cost = 3 − 1 = 2`. The original five nodes `x, y, r, u, v` become three, `u, v, u ∧ v`. Depth stays at 2.

Keep the same candidate and vary only the outside uses of the old nodes.

| Other logic still needs | Removable nodes | Candidate cost | Net gain | Gain test |
|---|---|---|---|---|
| Neither `x` nor `y` | `r, x, y` | 1 | 2 | Passes by default |
| Only `x` | `r, y` | 1 | 1 | Passes by default |
| Both `x` and `y` | `r` | 1 | 0 | Needs `-z` |

These figures describe one candidate in the drawing. The `Gain` printed by `rewrite -v` measures the actual difference in node count across the entire pass.

### Step 4. Check the level budget

By default ABC works backward from the outputs to determine the latest allowable level of each node. If the network depth limit is `D` and the longest remaining path from a root to an output crosses `k` more ANDs, the replacement root must be ready by level `D − k`.

For example, `D = 7` and `k = 3` leave a budget of level 4. An old root at level 3 may move to level 4. A candidate at level 5 fails the default check even if it saves more nodes. `-l` relaxes the level constraint. `-z` relaxes the gain requirement. With `-z` alone the level check still applies.

### When to try a zero-gain replacement

Start with plain `rewrite` for immediate savings. When gains taper off and other optimization passes follow, try `rewrite -z`. In the last row of the table, the new node `u ∧ v` becomes available for another part of the network to reuse. The flag allows a tie and still rejects negative gain. Future savings are possible but uncertain.

| Observation | Next step | What to check |
|---|---|---|
| Long chains dominate depth | [`balance`](balance.md) | Regroup the AND trees and compare `lev`. |
| Common factors span more than a four-leaf cut | [`refactor`](refactor.md) | Factor a local function with a larger input boundary. |
| Nearby intermediate results look useful | [`resub`](resub.md) | Search directly for reusable signals and small combinations of them. |
| You want to assess the value of ties | [`resyn2`](resyn2.md) or a controlled comparison | Hold the input and later passes fixed, vary only `-z`, compare final `and` and `lev`, and verify with [`cec`](cec.md). |

**Search limits.** This revision keeps at most 250 cuts per node and evaluates only eligible cuts with exactly four leaves. The scan skips persistent nodes and nodes with more than 1,000 fanouts. At each target it picks a feasible candidate with the largest net gain among the candidates it sees. Earlier changes affect later decisions, so a pass with no gain can still leave other opportunities. For an FPGA LUT objective, compare results after running [`if`](if.md) with identical mapping settings.

## Options

Use `rewrite [-lzvwh]` for normal rewriting or `rewrite -x` for separate library precomputation. Each occurrence of a Boolean switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-l` | Level constraint on | Passing it once removes the constraint. Depth may grow. |
| `-z` | Off | Accept a net saving of zero to expose different structures for later passes. |
| `-v` | Off | Print cut, candidate, rewrite, gain and timing statistics. |
| `-w` | Off | Print detailed subgraph statistics. |
| `-h` | — | Show usage. |
| `-x` | Off | Omitted from help. Precompute the library, write or overwrite `npn4_aig_array.txt` in the current directory and return without rewriting the network. |

## Pitfalls

- Small circuits may have no eligible four-leaf cuts. This revision also skips a cut when more than two of its leaves each have just one fanout. Try [`refactor`](refactor.md) to extract common factors.
- `-z` permits replacements that leave the node count unchanged. Compare the results of the entire sequence to see whether those changes helped.
- The source contains `case 'p'`, but the option string excludes `p`, so `-p` is unavailable.

## Source and further reading

### Follow the call chain from the command to the AIG

1. **Enter the rewriter.** [`Abc_InitRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L101-L109) registers the command. [`Abc_CommandRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L893-L993) parses switches, checks the network type and choices, saves a backup and calls [`Abc_NtkRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRewrite.c#L61-L102). Both files are named `abcRewrite.c`. Look in `abcc` for the command and `abci` for the implementation.
2. **Prepare the library.** [`Rwr_ManStart(0)`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrMan.c#L47-L95) gets the decomposition manager's lookup tables. At initialization, [`Dec_ManStart`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/dec/decMan.c#L45-L56) calls [`Extra_Truth4VarNPN`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/misc/extra/extraUtilMisc.c#L643-L716) to build class, permutation and polarity maps. [`Rwr_ManLoadFromArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L472-L503) restores the built-in subgraphs. [`Rwr_ManPreprocess`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrDec.c#L49-L77) groups candidates by class and builds decomposition graphs for evaluation.
3. **Enumerate and filter cuts.** [`Abc_NtkStartCutManForRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRewrite.c#L210-L234) limits cut size and count. [`Rwr_NodeRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L75-L130) calls [`Abc_NodeGetCutsRecursive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcCut.c#L405-L412) for cuts, filters out small cuts and those with limited sharing, and binds leaves according to the lookup tables.
4. **Estimate savings and cost.** After [protecting the cut leaves](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L139-L169), [`Abc_NodeMffcLabelAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcRefs.c#L100-L156) decrements and restores references, leaving removable nodes marked. [`Rwr_CutEvaluate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L254-L282) visits candidates in the class, calls [`Dec_GraphToNetworkCount`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/dec/decAbc.c#L167-L225) to check sharing and the node and level limits, then [records the best gain](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrEva.c#L320-L340).
5. **Apply the replacement.** The [`Abc_NtkRewrite` loop](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRewrite.c#L107-L147) tests gain and `-z`, then restores the output polarity. [`Dec_GraphUpdateNetwork`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/dec/decAbc.c#L240-L255) builds the new structure and calls [`Abc_AigReplace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abc/abcAig.c#L850-L874) to reconnect the network and update forward and reverse levels when enabled. [`Rwr_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrMan.c#L143-L156) reports totals for the pass.

### Two checks you can do in the source

- **Find the cross-pairing in the library.** [Line 124 of the array](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L124) includes the encoded pair `0x0070,0x001a`. Following the loader above, shift the first value right by two bits to get 28, and the second right by one to get 13. In the [first array entries](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L50-L57), these node IDs represent `¬d ∧ ¬b` and `¬c ∧ ¬a`. Binding all four inputs with inverted polarity gives exactly `(b ∧ d) ∧ (a ∧ c)`.
- **Reconcile the level formula.** [`Abc_NtkStartReverseLevels`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcTiming.c#L1368-L1382) records the original depth. The rewriter requests zero extra levels. [`Abc_ObjRequiredLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcTiming.c#L1284-L1313) computes `D + 1 − LevelR`. The reverse level counts the root itself, so `LevelR = k + 1` and the result is `D − k`.

### Paper and precomputation

Alan Mishchenko, Satrajit Chatterjee and Robert Brayton, [DAG-Aware AIG Rewriting: A Fresh Look at Combinational Logic Synthesis](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) ([DAC 2006](https://doi.org/10.1145/1146909.1147048)). Figure 1 gives the algorithm. Figures 2 and 3 illustrate how sharing affects candidate selection. The paper draws a three-input function for clarity. The implementation in this revision applies the four-leaf filter described above.

A normal run reads the built-in array. Specifying `-x` sends [`Rwr_Precompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrMan.c#L310-L315) through the precomputation branch, where [`Rwr_ManWriteToArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/rwr/rwrUtil.c#L426-L441) writes a file in the current directory.
