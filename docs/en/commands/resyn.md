# `resyn`

[简体中文](../../zh/commands/resyn.md)

Alternate balancing and local rewriting in a six-step `abc.rc` alias for a compact optimization baseline.

![Balance and rewrite → Zero-gain rewrite, balance → Repeat the pair → depth 4 · On pilot the six passes keep 20 ANDs but cut depth from 7 to 4. A zero-gain rewrite may expose a new grouping for the next balance pass.](../figures/resyn.svg)

## When to use

If the design contains deep AND chains and possibly repeated small functions, try `resyn` and measure node count and depth independently. For a sequence that also includes refactoring, see [`resyn2`](resyn2.md).

## Quick start

Start ABC in the handbook root and enter `source abc.rc` to load the example scripts.

```abc
alias resyn
read examples/pilot.blif
strash
print_stats
resyn
print_stats
```

Use `alias resyn` to check the definition loaded in this session. The example keeps `and` at 20 and reduces `lev` from 7 to 4. Counting nodes alone would miss the depth improvement.

```abc
read examples/lab/adder8.blif
strash
print_stats
balance
rewrite
rewrite -z
print_stats
balance
rewrite -z
balance
print_stats
```

The second run expands the alias into its six operations and inserts a checkpoint after step 3. The 8-bit adder drops from 72 ANDs to 65 and still has 65 after the final three steps. All three measurements show 18 levels.

## How it works

### Why balance again after rewriting

| Steps | Operations | Purpose |
|---|---|---|
| 1–2 | `balance → rewrite` | Shorten serial dependencies, then find local replacements that save ANDs. |
| 3–4 | `rewrite -z → balance` | Allow zero-gain rewrites and rebalance the resulting AND trees. |
| 5–6 | `rewrite -z → balance` | Try another round on the changed structure. |

For example, `(a ∧ b) ∧ (c ∧ d)` and `(a ∧ c) ∧ (b ∧ d)` each take 3 ANDs and 2 levels. With no outside sharing the change saves zero nodes, which `rwz` permits. A later region requiring `a ∧ c` may now reuse it. Balancing in turn changes which local boundaries a rewrite can use.

Equal `and` and `lev` values establish only that these two measurements match. To assess the second half of the flow for a target technology, insert a checkpoint as in the second example and compare mapped results at both checkpoints.

## Options

This `abc.rc` alias takes no independent options. Inspect it with `alias resyn`. To tune a specific step, expand the sequence as in the second example and adjust the relevant [`balance`](balance.md) or [`rewrite`](rewrite.md).

## Pitfalls

- Start with a plain AIG. An explicit [`strash`](strash.md) keeps both measurements in the same representation. If starting with `abc -s`, load `source abc.rc` first.
- Avoid `resyn -h` to inspect the definition. Earlier passes can already have run when the extra argument reaches the last step.

## Source and further reading

- [Six steps in resyn](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L110)
- [Definition of b](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L28)
- [Definitions of rw and rwz](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L82)
- [Regroup ANDs by level](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcBalance.c#L268-L281)
- [Rewrite defaults and the zero-gain switch](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L893-L967)
- [Alias lookup and definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572)
- [Expansion and argument forwarding for multi-step aliases](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- Algorithmic background in [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf).
