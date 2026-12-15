# `refactor`

[简体中文](../../zh/commands/refactor.md)

Derive a fresh factored expression from a local truth table and try to implement the same function with fewer AND nodes.

![What does factoring out a save? Each ∧ costs one AND. The ∨ also costs one AND through inverted edges. The saving assumes both old products can be removed.](../figures/refactor.svg)

## When to use

Try `refactor` when several branches repeat a condition or when the four-input scope of [`rewrite`](rewrite.md) is too small. It requires a structurally hashed AIG with no choice nodes. Run [`strash`](strash.md) to create one. With `abc.rc` loaded, `rf` expands to `refactor` and `rfz` to `refactor -z`.

## Quick start

```abc
read examples/pilot.blif
strash
print_stats
refactor -v
print_stats
```

`Nodes considered` counts attempted nodes. `Nodes refactored` counts successful changes. Use `Gain` and the two `and` counts to see the net savings.

Run again after [`balance`](balance.md) changes the shape of the logic trees. The two reports below isolate the effect of refactoring.

```abc
read examples/pilot.blif
strash
balance
print_stats
refactor -v
print_stats
```

**Measured on the example.** Refactoring alone saves no nodes. On the balanced input, `and` drops from 20 to 19 while `lev` stays at 4. The shape of the tree affects which local changes pass the gain test.

## How it works

For example, `(a ∧ b) ∨ (a ∧ c)` can be factored as `a ∧ (b ∨ c)`. In an AIG with AND nodes and complemented edges, the first form costs three AND nodes in isolation, the second only two. If other outputs still use `a ∧ b` and `a ∧ c`, those nodes must stay, so factoring may save nothing.

1. Work upstream from a target node, favoring paths that split and reconverge. A set of boundary signals defines the local circuit.
2. Compute its truth table on those signals, derive an irredundant sum of products and factor that expression.
3. Estimate how many old nodes can disappear and how many new ones are needed. Replace the region in the current AIG if the net saving and level constraints are met.

### Why balancing first can matter

Start with the two products in the example as the root’s direct inputs. The initial cut is `{ab, ac}`. Expanding `ab` gives `{a, b, ac}`. Expanding `ac` exposes only one new signal, `c`, because `a` is already present. The result `{a, b, c}` still has 3 leaves. This is how paths that split and reconverge can expose more logic within the same input budget.

`Abc_NodeFindCut` starts at the two direct fanins. It favors expansions exposing fewer new signals, subject to leaf and fanout limits. `balance` changes the grouping of direct fanins, so a subsequent search can find a different cut for the same output function. The second run demonstrates this order dependence.

### Compare the cut, removable nodes and net gain

| Other uses of the old products | Removable nodes | New nodes | Net gain |
|---|---|---|---|
| Neither product is shared | 3 | 2 | 1, meeting the default threshold. |
| One product has another user | 2 | 2 | 0, requiring zero gain to be allowed. |
| Both products have other users | 1 | 2 | −1, rejected. |

This calculation assumes both nodes of the new form must be created and the level limit is met. The implementation temporarily adds references to the cut leaves so they stay outside the removable set. It then marks the maximum fanout-free cone and estimates added cost. If `b ∨ c` already exists and can be reused, the new-node count falls to 1 in all three rows.

Check `Nodes considered` first. With many attempts but few changes, test `-z` and a larger `-N` separately to investigate the gain threshold and boundary selection. To vary the cut selection strategy, compare [`drf -e`](drf.md).

## Options

`refactor [-N n] [-M n] [-C n] [-lzvh]`. Pass numbers as separate arguments. Each occurrence of a Boolean switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-N n` | 10 | Maximum number of local inputs. Use 2–15. The parser accepts 0 and 1, but the initial cut already has two inputs. |
| `-M n` | 1 | Minimum net nodes saved per ordinary replacement, a nonnegative integer. Constant results are accepted separately. |
| `-l` | Level constraint on | Passing it once removes the constraint. Depth may grow. |
| `-z` | Off | Allow zero gain. When on, this overrides `-M` and sets the threshold to 0. `-M 0` also enables it. |
| `-v` | Off | Print refactoring statistics and timings. |
| `-h` | — | Show usage. |
| `-C n` | 16 | Undocumented. Accepts a nonnegative limit on the inputs of a containing cone. The normal command line leaves this step inactive. |

## Pitfalls

- `-N` bounds the inputs. The region can have more internal nodes. Each additional actual input doubles the row count of a full truth table.
- The source has `case 'd'` but the option string `NMClzvh` omits `d`. In this revision `-d` cannot enable don't-care computation. Changing `-C` alone cannot enable it either.
- The statistics retain a `BDD` label. This implementation computes a truth table directly and then calls `Kit_TruthToGraph`.

## Source and further reading

- [Abc_NodeBuildCutLevelOne_int ranks expansions by newly exposed signals](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcReconv.c#L319-L373)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L109) · [Options, defaults and input checks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1007-L1146)
- [Local and containing cuts](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcReconv.c#L256-L302) · [Cut and refactoring calls](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L346-L384)
- [Truth table and acceptance test](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L152-L220) · [Sum of products and factoring](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/bool/kit/kitGraph.c#L356-L370) · [Statistics](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcRefactor.c#L296-L310)
