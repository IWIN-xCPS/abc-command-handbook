# `balance`

[简体中文](../../zh/commands/balance.md)

Regroup a deep chain of ANDs so more gates can evaluate in parallel. The resulting AND-inverter graph (AIG) replaces the current network.

![Four inputs, three ANDs, three levels in a chain or two in a tree](../figures/balance.svg)

## When to use

Try `balance` (short form `b`) when a chain of gates stretches a path from input to output. Combine it with [`rewrite`](rewrite.md) if you also want to reduce the AND count. Start with a loaded network. If it is not already an AIG, the command first attempts [`strash`](strash.md).

## Quick start

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
```

Running `strash` explicitly puts both measurements in the same representation. Compare `lev` (logic levels) first, then `and` (AND nodes). A shorter path can use the same number of nodes.

Reload the original design, allow duplication of shared logic, and compare the final values with the previous run.

```abc
read examples/pilot.blif
strash
balance -d
print_stats
```

**Measured on the example.** The original AIG has 20 ANDs and 7 levels. Plain `balance` gives 20 ANDs and 4 levels. With `balance -d` it takes 21 ANDs for the same 4 levels. Allowing duplication costs one extra node here without improving depth.

### Controlled comparison

Each entry gives **ANDs / AIG levels**. The first result is the hashed graph. Each balancing pass starts from that graph independently.

| Design | `strash` | `balance` | `balance -d` | `balance -s` |
| --- | --- | --- | --- | --- |
| `pilot` | 20 / 7 | 20 / 4 | 21 / 4 | 21 / 4 |
| `shared` | 5 / 2 | 5 / 2 | 5 / 2 | 5 / 2 |
| `adder8` | 72 / 18 | 72 / 18 | 80 / 18 | 80 / 18 |
| `mux16` | 45 / 8 | 45 / 8 | 45 / 8 | 45 / 8 |
| `i10` | 2675 / 50 | 2396 / 37 | 3153 / 36 | 3153 / 36 |

The carry in `adder8` propagates bit by bit. Default balancing leaves 18 levels. Allowing duplication adds 8 ANDs without shortening the path. On `i10`, duplication buys one level, from 37 to 36, for 757 extra ANDs. Favor the smaller graph unless that level improves timing after mapping.

Start ABC at the handbook root with `abc.rc` loaded. Run `read examples/lab/adder8.blif; strash; balance -d; print_stats; cec examples/lab/adder8.blif`. Use a fresh session for each comparison. Replace `balance -d` with `balance` or `balance -s`, or omit the step. The final `cec` checks equivalence against the input.

Find `pilot` in `examples/` and the other three BLIF designs in `examples/lab/`. The external `i10` input is not bundled. See [inputs and reproduction](../experiments.md).

## How it works

Suppose all four inputs arrive together and no other logic uses the intermediate results. Evaluating `((a ∧ b) ∧ c) ∧ d` takes three successive AND levels. In `(a ∧ b) ∧ (c ∧ d)` the two input pairs can evaluate together. Both trees have three gates, but the second takes only two levels.

ABC flattens a region of ANDs and pairs its inputs by level, combining early signals first. Among eligible pairs, it favors a pair whose result already exists. A complemented edge ends the expansion. By default a node with several users ends it too.

### Work through unequal arrival levels

Give each primary input level 0. An AND output has level `1 + max(left level, right level)`. Complementing an edge adds no AND level. Suppose the signals to combine are `a, b, c, t`. The first three are ready at level 0 and a separate subcircuit produces `t` at level 3. Treat `t` as a boundary signal that cannot be expanded.

| Grouping | Calculation | Output level |
|---|---|---|
| `((t ∧ a) ∧ b) ∧ c` | Three serial operations after `t` produce levels 4, 5 and 6. | 6 |
| `(t ∧ a) ∧ (b ∧ c)` | The two subtrees arrive at levels 4 and 1, then merge. | 5 |
| `t ∧ ((a ∧ b) ∧ c)` | Combine the early inputs by level 2, then wait for `t`. | 4 |

All three forms use 3 ANDs. The last tree looks asymmetric, yet `t` must still cross at least one AND. Level 4 is therefore a lower bound for this example. Splitting purely by leaf count would miss the arrival differences.

### Find a tree to regroup inside a graph with sharing

1. **Choose a boundary.** Work back from the root and collect the ANDs that can be flattened. In `¬(a ∧ b) ∧ c` the inversion has to stay in place. By default, a node with several users also remains an indivisible signal.
2. **Handle repeated inputs.** Keep one copy of a repeated signal because `x ∧ x = x`. If both `x` and `¬x` occur in the same AND region, its result is constant 0.
3. **Merge one pair at a time.** Sort the rebuilt boundary signals by decreasing level and take the earliest one. By default, among candidates at the level of the second-earliest signal, prefer a partner whose AND already exists. Reinsert the result in level order and repeat until one root remains.
4. **Reuse completed work.** When several outputs lead back to the same old node, its rebuilt counterpart may already be available. Optimizing each tree in isolation can miss opportunities to save nodes across the graph.

### Choose an option for the bottleneck

In the example, `match` is the AND of eight inputs. A serial chain costs 7 levels, while a standalone balanced tree takes 3 for simultaneous inputs. The design also has `mux` and `parity` outputs, and several branches use `a ∧ b`. The 4 levels printed by `print_stats` are the **maximum across outputs**. That measurement alone does not show the level of `match`.

| Problem | Comparison | Decision |
|---|---|---|
| An AND chain delays an output | Default `balance` versus the input | A lower `lev` can be worthwhile even with unchanged `and`. |
| A shared node blocks regrouping on deep paths | Reload and try `balance -d` | Keep extra nodes only if they buy worthwhile depth reduction. |
| Intermediate reuse matters | Reload and try `balance -l` | A later partner can participate, so recheck depth. |
| A common factor or Boolean identity may help | [`refactor`](refactor.md) or [`rewrite`](rewrite.md) | Regrouping ANDs alone cannot apply distributivity. |

Start each comparison with the same input. Use [`cec`](cec.md) to check combinational function independently. To identify which output limits depth, inspect the individual output cones.

## Options

`balance [-ldsxvh]`. Each occurrence of a Boolean switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-l` | Level priority on | Passing it once relaxes the level constraint on pairing, giving sharing more opportunities. |
| `-d` | Off | Expand through shared nodes, allowing logic duplication. |
| `-s` | Off | Mark and count critical nodes and relax the sharing boundary. |
| `-x` | Off | Use the balancing path that recognizes multi-input XORs. |
| `-v` | Off | Print statistics with `-x`. The regular AND path does not receive this flag. |
| `-h` | — | Show usage. |

## Pitfalls

- The help for `-s` mentions critical paths. In this revision the AND collector checks whether `-s` is active without testing each node's critical mark. Duplication can extend beyond those paths.
- `-x` selects a separate implementation that receives neither `-d` nor `-s`.
- `lev` measures AIG depth. Assess physical delay using mapped cells and wiring.

## Source and further reading

- [Abc_NtkBalance creates a new graph and controls critical-path marking](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L53-L82)
- [Abc_NtkBalancePerform visits logic cones from combinational outputs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L102-L134)
- [Abc_NodeBalanceFindLeft bounds the eligible partner levels](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L154-L177)
- [Abc_NtkMarkCriticalNodes marks nodes within one level of criticality](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L612-L620)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L103-L104) · [Input conversion, options and network replacement](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L170-L261)
- [Pairing and reuse](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L192-L216) · [Tree rebuilding](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L241-L286) · [Expansion boundary](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L345-L373) · [XOR path](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L4385-L4405)
- [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) discusses alternating balancing and rewriting.
