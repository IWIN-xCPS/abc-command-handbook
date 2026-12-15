# `resub`

[简体中文](../../zh/commands/resub.md)

Find signals that the circuit already computes nearby. Reuse one directly or combine them with a few new AND nodes to replace the target logic.

![(a∧b) ∨ (a∧c) → Reuse nearby t = b∨c → Build just a∧t · If t already exists, one new AND completes the expression. Savings depend on which old nodes can be removed.](../figures/resub.svg)

## When to use

Try resubstitution when outputs share intermediate conditions. [`refactor`](refactor.md) extracts factors from a local function, while `resub` looks for existing signals to reuse. Start with a structurally hashed AIG from [`strash`](strash.md) with no choice nodes. With `abc.rc` loaded, `rs` expands to `resub` and `rsz` to `resub -z`.

## Quick start

Both examples first use [`balance -d`](balance.md) to allow logic duplication. Then test whether `resub` can recover any of that cost through signal reuse.

```abc
read examples/pilot.blif
strash
balance -d
print_stats
resub -v
print_stats
```

Compare `Gain` with the change in `and`, then check `lev`. The `Used replacements` counter is for direct signal reuse. Solutions using one new AND appear separately under `Used single ANDs`.

Next allow only constants and existing signals. Compare `Gain` with the first run to see what allowing one new node changed.

```abc
read examples/pilot.blif
strash
balance -d
print_stats
resub -N 0 -v
print_stats
```

**Measured on the example.** Both runs start at 21 ANDs and 4 levels. The default one-node budget gets down to 20 ANDs at the same depth. With `-N 0` the count stays at 21. Allowing one new node can release several old ones.

## How it works

Suppose the target is `(a ∧ b) ∨ (a ∧ c)` and a nearby signal already computes `t = b ∨ c`. Now `a ∧ t` gives the same result. ABC calls a candidate signal such as `t` a *divisor*. If all three original AND nodes can disappear, adding one still saves two.

ABC simulates candidate signals over combinations of local boundary inputs. It tries constants and direct reuse first, then combinations within the new-node budget. By default it checks for agreement on every input combination. A bounded observability don't-care (ODC) computation allows differences that downstream logic cannot observe.

### Work out a candidate truth table

Order `abc` from `000` through `111` in binary order. Suppose another output uses `t`, keeping it available after removal of the old logic. Concatenate the eight results for each signal.

| Signal | Eight values |
|---|---|
| `a` | `00001111` |
| `t = b ∨ c` | `01110111` |
| Old target `(a ∧ b) ∨ (a ∧ c)` | `00000111` |
| Candidate `a ∧ t` | `00000111` |

Neither `a` nor `t` matches the target alone. Without another direct match, `-N 0` stops here. With `-N 1`, a bitwise AND of those two rows yields the target exactly. If `t` itself depended on the target, using it would create a combinational loop and disqualify it as an independent input.

### What the three budgets control

`-K` limits local variables for comparison. `-N` limits how existing signals can be combined. `-M` finally tests savings after subtracting new nodes from removable nodes. The search tries constants and direct connections, then specific forms costing up to 1, 2 and 3 nodes in stages. It does not enumerate every Boolean circuit within the budget.

`-F` changes which assignments require a match. If the only user of `x` is `y = enable ∧ x`, changes in `x` cannot reach `y` when `enable = 0`. Ignoring such cases requires that every other user also hide the difference and that the condition can be captured on the local boundary. Extending the observation window adds computation.

## Options

`resub [-K n] [-N n] [-M n] [-F n] [-lzvwh]`. Pass numbers as separate arguments. Each occurrence of a Boolean switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-K n` | 8 | Maximum cut inputs, 4–16. Larger limits increase the number of combinations to simulate. |
| `-N n` | 1 | Allow 0–3 new nodes per candidate. Zero still tries constants and direct reuse. |
| `-M n` | 1 | Minimum net nodes saved per replacement, a nonnegative integer. |
| `-F n` | 0 | Fanout levels used to compute ODCs. Zero disables the computation. When enabled, use 1–9 with `-K` in 5–15. |
| `-l` | Level constraint on | Passing it once relaxes the level constraint. Depth may grow. |
| `-z` | Off | Set the savings threshold to zero, overriding `-M`. Equivalent to `-M 0`. |
| `-v` | Off | Report candidates, replacement types, gain and timings. |
| `-w` | Off | Print detailed ODC statistics when `-F` enables the computation. |
| `-h` | — | Show usage. |

**Experimental export** writes binary problem instances. Both `-P` and `-D` must be positive to open a file.

| Option | Default | Effect |
|---|---|---|
| `-P n` | 0 | Collect at most 2ⁿ problems. |
| `-D n` | 0 | Allocate 2ⁿ truth-table slots per problem. The last two hold the care sets for output zero and one. Help recommends 4–7. |
| `-V n` | 8 | Sets the same input limit as `-K`. The last one supplied wins. |

For export, keep the default input limit of 8. Avoid `-V 4` or `-K 4`. The [simulation table](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L331-L340) stores at least four bytes per slot, but the export size check expects two bytes for four inputs. A build with assertions may abort.

## Pitfalls

- `-z` lowers the acceptance threshold. This revision stops searching before new nodes would cancel all savings, so the flag may have no visible effect.
- Export in a separate directory and retain the original design. Help says export skips resubstitution, but only candidates written to the file return early. Full-size cuts and nodes visited after the quota is reached can still be rewritten. Use the filename printed at the start of collection.

## Source and further reading

- [Cut construction, care computation and gain filtering](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L215-L246)
- [Direct reuse and one-gate tests in Abc_ManResubDivs0 and Abc_ManResubDivs1](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L1145-L1196)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L73) · [Options and checks](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L637-L828) · [ODC bounds](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcOdc.c#L163-L176)
- [Candidate collection and simulation](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L1952-L1978) · [Staged search](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L2006-L2083) · [Gain filter and network update](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L233-L260)
- [Export file](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L164-L180) · [Write conditions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcResub.c#L1980-L2004) · [Standardizing Boolean Transforms](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf)
