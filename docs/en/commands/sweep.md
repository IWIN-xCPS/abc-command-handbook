# `sweep`

[简体中文](../../zh/commands/sweep.md)

Clean dangling logic, propagate constants and bypass removable buffers and inverters in a logic network.

![x = a∧0 → Propagate x = 0 → y = b∨x becomes b · Once y can use b directly, x can disappear if it has no remaining users. Sweep applies these simplifications across the logic network.](../figures/sweep.svg)

## When to use

Run `sweep` (alias `sw`) after [`read`](read.md) and before [`strash`](strash.md). For just the logic unreachable from outputs, try [`cleanup`](cleanup.md). To merge functionally equivalent nodes in an already hashed AIG, try [`ifraig`](ifraig.md).

## Quick start

```abc
read examples/pilot.blif
addbuffs
print_stats
sweep -v
print_stats
```

`addbuffs` deliberately inserts buffers to make the cleanup visible. The logic node count `nd` drops from 47 to 14, a reduction of 33. The change from `cube` to `bdd` indicates that the representation of local functions also changed.

```abc
read examples/pilot.blif
addbuffs
print_stats
sweep -s -v
print_stats
```

Restricting the sweep to single-input nodes still takes `nd` from 47 to 14, yet the log reports 39 removals. The `-s` counter increments once per rewired fanin. A buffer with several users can contribute several times. Subtract the two `nd` values for the net node reduction.

## How it works

### Why simplifications cascade

Let `t = a ∧ 0`, `u = t ∨ b` and `y = u ∧ c`. Propagating the constant makes `t = 0`. Substituting into `u` leaves just `b`, so `y` can use `b` and `c` directly. One simplification turned the next multi-input node into a single-input node.

The default path converts local node functions to binary decision diagrams (BDDs), removes dangling logic and drops inputs that the functions do not depend on. It propagates constants, buffers and inversions into fanouts. Newly simplified nodes join the work queue. A final cleanup removes unused logic.

### When to sweep single-input nodes only

`-s` converts local functions to AIGs, bypasses buffers and folds inversions into the inputs of consuming nodes. It skips inverters driving combinational outputs directly. The second example still shows `nd = 14`. The following `aig = 20` measures the local functions. The overall representation remains a logic network.

## Options

`sweep [-svh]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-s` | Off | Process buffers and inverters only, using local AIG functions. |
| `-v` | Off | Print a cleanup count. The two paths count different things. |
| `-h` | — | Show usage. |

## Pitfalls

- The default path depends on the `ABC_USE_CUDD` build option. Without it, `Abc_NtkSweep` is a stub. Check the statistics even when the command reports success.
- Cleanup changes the original buffering and named intermediate structure. Keep the input if later steps need those nodes.

## Source and further reading

- [Short alias sw](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L94)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L107)
- [Abc_CommandSweep selects one of two paths](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L431-L480)
- [CUDD build condition](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L565-L565)
- [Propagation, reporting and the CUDD-free stub in Abc_NtkSweep](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L606-L694)
- [Abc_NtkSweepBufsInvs rewires and counts individual fanins](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L968-L1018)
