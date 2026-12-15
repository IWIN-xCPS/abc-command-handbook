# `prove`

[简体中文](../../zh/commands/prove.md)

Combine SAT, logic rewriting and equivalent-node merging to decide whether a single-output combinational network can produce 1.

![SAT with a conflict budget → Simplify if undecided → Retry on reduced logic · For m = f ⊕ g, a satisfying input exposes a difference. UNSAT proves equality. Reaching a conflict limit alone decides neither case.](../figures/prove.svg)

## When to use

Use this on a combinational [`miter`](miter.md) that may benefit from simplification if direct [`sat`](sat.md) stalls. To compare two files while keeping your current network, see [`cec`](cec.md).

## Quick start

```abc
miter examples/flows/and.blif examples/flows/or.blif
prove -v
```

Look for `SAT solving` and `SATISFIABLE` after `ITERATION 1`. The input `a=1,b=0` distinguishes AND from OR. The first SAT call settles it, so no rewrite is needed even though the log shows `Rewriting = yes`.

```abc
miter -i examples/flows/and.blif examples/flows/or.blif
prove -r -f
print_status
```

With `-r -f` both simplifications are disabled. A direct query for `AND ∧ ¬OR` gives `UNSATISFIABLE` and `Status = 1`, proving the implication.

## How it works

### Inside one round

ABC copies the current AIG or converts a logic network into an AIG. Each round first tries SAT with a conflict budget. If undecided, it can try [`rewrite`](rewrite.md), [`refactor`](refactor.md) and [`balance`](balance.md), checking for a constant target after each transformation.

FRAIG then uses simulation to suggest equivalent nodes and SAT to validate merges. For example, `a ∧ (b ∨ c)` and `(a ∧ b) ∨ (a ∧ c)` differ structurally. Proving equality reduces their XOR to 0.

### Read the budget

By default the main SAT budget starts at 5000 conflicts and doubles per round. The FRAIG budget starts at 2 and grows eightfold. An unresolved query can go through optional BDD construction and one final SAT attempt. A final `UNDECIDED` leaves the result open.

## Options

`prove [-N num] [-C num] [-F num] [-G num] [-L num] [-I num] [-rfbvh]`. Each toggle reverses its setting.

| Argument | Default | Effect |
| --- | --- | --- |
| `-N` | 6 | Maximum rounds. |
| `-C` | 5000 | Initial miter SAT conflict budget. |
| `-F` | 2 | Initial FRAIG conflict budget. |
| `-G` | 8 | Per-round multiplier for the FRAIG budget. |
| `-L` | 0 | Final SAT conflict budget. Zero is unlimited. |
| `-I` | 0 | Cumulative inspection budget in the iterative flow. Zero is unlimited. |
| `-r` | On | Enable rewriting, refactoring and balancing. |
| `-f` | On | Enable FRAIG merging. |
| `-b` | Off | Try BDDs in builds with CUDD. |
| `-v` | Off | Show budgets and per-round results. |
| `-h` | — | Print usage. |

## Pitfalls

- The processed copy replaces the network. Supply one output and no registers.
- The `-r -f` shortcut uses `-L` for conflicts and skips iterations, BDDs and `-I`. Setting `-C` alone cannot bound the final solve.

## Source and further reading

- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L110) · `abcCec.c`
- [Entry point, preconditions and network replacement](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1347-L1510) · `abcCec.c`
- [Iteration defaults](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/fraig/fraigMan.c#L43-L78) · `fraigMan.c`
- [Direct SAT and round order](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcProve.c#L85-L192) · `abcProve.c`
- [BDD and final SAT](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcProve.c#L194-L235) · `abcProve.c`

- [Improvements to Combinational Equivalence Checking](https://people.eecs.berkeley.edu/~alanmi/publications/2006/iccad06_cec.pdf) discusses combining logic transformations with SAT for equivalence checking.
