# `resyn2rs`

[简体中文](../../zh/commands/resyn2rs.md)

Insert eight resubstitution passes among the ten steps of `resyn2` to find reusable signals over progressively larger local regions.

![Resubstitute at K = 6, 8 → Expand to K = 10, 12 → Finish with rwz and balance · At each cut size the script interleaves two searches with the resyn2 passes. The first allows one new node and the second allows two.](../figures/resyn2rs.svg)

## When to use

If you suspect unused sharing opportunities across outputs after [`resyn2`](resyn2.md), try `resyn2rs` or its synonym `r2rs`. For a fair comparison, start each script from the same [`strash`](strash.md) result.

## Quick start

Start ABC in the handbook root and enter `source abc.rc` to load the example scripts.

```abc
read examples/lab/adder8.blif
strash
print_stats
resyn2rs
print_stats
```

The 8-bit adder drops from 72 ANDs to 56 at the same depth of 18. The saving of 16 belongs to the entire flow. An individual resubstitution pass may account for only part of it.

```abc
alias r2rs
read examples/lab/shared.blif
strash
print_stats
r2rs
print_stats
```

`alias r2rs` shows the complete expansion. The second design drops from 5 ANDs to 3 and stays at 2 levels. The calculation below shows how 3 nodes suffice.

## How it works

### How four groups of searches interleave

`rs` stands for [`resub`](resub.md). The first call in each group uses the default `-N 1`, and the second allows up to 2 new nodes. `-K` bounds the number of boundary signals. Read each row left to right.

| Steps | Operations |
|---|---|
| 1–4 | `b → rs -K 6 → rw → rs -K 6 -N 2` |
| 5–8 | `rf → rs -K 8 → b → rs -K 8 -N 2` |
| 9–12 | `rw → rs -K 10 → rwz → rs -K 10 -N 2` |
| 13–16 | `b → rs -K 12 → rfz → rs -K 12 -N 2` |
| 17–18 | `rwz → b` |

Removing all `rs` calls leaves exactly `resyn2`. The other steps regroup logic with [`balance`](balance.md) and change local implementations with [`rewrite`](rewrite.md) and [`refactor`](refactor.md), giving later searches different signals to work with.

### Reuse across three outputs

The second example has three outputs. `y = (a ∧ b) ∧ (c ∧ d)` uses 3 ANDs. Each of `ac = a ∧ c` and `bd = b ∧ d` uses 1. Replacing `y` with `ac ∧ bd` frees all 3 nodes of the old implementation and requires just one new root. Only `ac`, `bd` and `y` remain. This explains one way to reach the observed size. The final count alone cannot identify which step found it.

## Options

The alias takes no independent options. After loading `abc.rc`, inspect it with `alias resyn2rs`. To tune a local `-K` or `-N`, expand the table and adjust the relevant `rs` call.

## Pitfalls

- This script operates on the ordinary network. The separate alias `&resyn2rs` first runs `&put`, invokes this script and finishes with `&get`.
- `-N 2` limits nodes added per replacement. A net saving is still required even when 2 new nodes are allowed. If runtime matters, compare with [`resyn`](resyn.md) or `resyn2` first.

## Source and further reading

- [Full definitions of resyn2rs and r2rs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L134-L135)
- [Baseline resyn2](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L111)
- [Shorthand for rewriting, refactoring and resubstitution](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L88)
- [Workspace transfers in &resyn2rs](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L138)
- [K and N defaults in Abc_CommandResubstitute](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L637-L691)
- [Staged search from direct reuse to multi-node replacements](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L2006-L2083)
- [Alias lookup and definition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572)
- [Expansion and argument forwarding for multi-step aliases](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- Algorithmic background in [DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) · [Standardizing Boolean Transforms](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf).
