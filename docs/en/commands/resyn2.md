# `resyn2`

[简体中文](../../zh/commands/resyn2.md)

Run a fixed sequence of ten AIG optimization passes that balance logic trees, rewrite small regions and refactor larger logic cones. The standard `abc.rc` defines the sequence as a script alias.

![Measured AND count and depth across ten passes on i10](../figures/resyn2.svg)

## When to use

Try `resyn2` as a baseline before FPGA or standard-cell mapping. It works on the regular network. If that network is not yet an AIG, the initial `balance` pass attempts the conversion. The examples run [`strash`](strash.md) explicitly so the before and after statistics use the same units.

## Quick start

**Run the standard script.** Load the `abc.rc` for this revision first. The first line shows the sequence bound to the alias in your session.

```abc
alias resyn2
read examples/pilot.blif
strash
print_stats
resyn2
print_stats
cec examples/pilot.blif
```

On this example, `and` (AND count) falls from 20 to 19 and `lev` (logic depth) from 7 to 4. The [`cec`](cec.md) check reports equivalence. Results depend on the input circuit.

**Inspect the intermediate result.** This expansion runs the same ten passes with an extra statistics check after pass 5. It also works without the aliases loaded.

```abc
read examples/pilot.blif
strash
print_stats
balance
rewrite
refactor
balance
rewrite
print_stats
rewrite -z
balance
refactor -z
rewrite -z
balance
print_stats
cec examples/pilot.blif
```

On this circuit the reports after passes 5 and 10 agree. Even when the AND count and depth stay the same, rewiring may create opportunities for later passes to share logic.

### Controlled comparison

Read **AND count / AIG levels**. The second experiment removes `-z` from passes 6, 8 and 9 together while preserving the ten commands and their order. The final column runs the standard script twice in succession.

| Design | `strash` | No `-z` | `resyn2` | Two runs |
| --- | --- | --- | --- | --- |
| `pilot` | 20 / 7 | 19 / 4 | 19 / 4 | 19 / 4 |
| `shared` | 5 / 2 | 3 / 2 | 3 / 2 | 3 / 2 |
| `adder8` | 72 / 18 | 56 / 18 | 56 / 18 | 56 / 18 |
| `mux16` | 45 / 8 | 45 / 8 | 45 / 8 | 45 / 8 |
| `i10` | 2675 / 50 | 1921 / 32 | 1829 / 32 | 1804 / 32 |

On `i10`, keeping all three `-z` flags saves 92 ANDs at depth 32. The comparison measures their combined effect. A second run saves another 25 ANDs. For an FPGA, compare mapped results too. The `pilot` AIG loses one AND, yet `&if -K 4` changes from seven LUTs in three levels to nine LUTs in two levels.

**Trace all ten passes on i10.** The control removes only `-z` from the standard passes. The last column subtracts the standard AND count from the control at the same step.

| Step | Standard pass | `resyn2` | No `-z` | ANDs saved |
| --- | --- | --- | --- | --- |
| 0 | `strash` | 2675 / 50 | 2675 / 50 | 0 |
| 1 | `balance` | 2396 / 37 | 2396 / 37 | 0 |
| 2 | `rewrite` | 2046 / 36 | 2046 / 36 | 0 |
| 3 | `refactor` | 1989 / 36 | 1989 / 36 | 0 |
| 4 | `balance` | 1981 / 32 | 1981 / 32 | 0 |
| 5 | `rewrite` | 1943 / 32 | 1943 / 32 | 0 |
| 6 | `rewrite -z` | 1872 / 32 | 1936 / 32 | 64 |
| 7 | `balance` | 1868 / 32 | 1933 / 32 | 65 |
| 8 | `refactor -z` | 1861 / 32 | 1926 / 32 | 65 |
| 9 | `rewrite -z` | 1831 / 32 | 1921 / 32 | 90 |
| 10 | `balance` | 1829 / 32 | 1921 / 32 | 92 |

Both runs reach 1943 ANDs before pass 6. Plain rewriting then saves 7 ANDs, while rewriting with zero-gain moves enabled saves 71. The passes that follow operate on different graphs. The gap at the end of pass 9 cannot measure the effect of pass 9 alone.

[Glossary](../glossary.md) · [Method and inputs](../experiments.md)

## How it works

### Why the three passes alternate

| Operation | Passes | Purpose |
| --- | --- | --- |
| [`balance`](balance.md) (`b`) | 1, 4, 7, 10 | Regroup AND trees to try to shorten the deepest path. |
| [`rewrite`](rewrite.md) (`rw`, `rwz`) | 2, 5, 6, 9 | Find equivalent structures for small regions and reuse existing nodes where possible. |
| [`refactor`](refactor.md) (`rf`, `rfz`) | 3, 8 | Treat a node and a region of its input logic as a function and try a different factorization. |

`rwz` expands to `rewrite -z` and `rfz` expands to `refactor -z`. For example, a replacement could introduce an `a ∧ b` node while keeping the total node count unchanged. If another output later needs `a ∧ b`, it can reuse that node.

### Why a single pass can miss a useful change

Consider two outputs `y = (a ∧ b) ∧ c` and `z = (a ∧ c) ∧ d` with all four inputs available together. The two trees cost four ANDs. Writing `y` as `(a ∧ c) ∧ b` lets both outputs reuse `a ∧ c`. The network now needs three ANDs and still has two levels. The key question is **which intermediate result can be reused**. This algebraic illustration uses only three inputs per output. It does not meet the four-leaf requirement of this revision's `rewrite` pass.

A change may also leave the node count unchanged. If a candidate removes three ANDs and adds three, its net gain is zero. With `-z` the rewriter can accept that candidate when its other tests pass. A subsequent `balance` encounters different fanouts, potentially changing where its AND trees end. Positive gains are still allowed. The switch itself leaves the level constraint in place.

### Reading the ten passes

- **Passes 1 through 5.** Shorten deep chains, then look for sharing across both small regions and larger cones. Pass 4 restores balance and pass 5 inspects the new local structures. None of these passes uses `-z`.
- **Passes 6 through 9.** Passes 6, 8 and 9 allow zero-gain replacements. To isolate this policy, remove just those three flags while preserving the order of all ten passes. A comparison with `resyn` also changes the length of the sequence and the number of refactoring passes.
- **Pass 10.** The last `balance` sees the connections left by the earlier passes. Node count and depth need not improve together. Record the final AIG, map it to the target technology and check equivalence.

### Choosing a comparison

| Question | Controlled comparison |
|---|---|
| Would a shorter logic chain suffice? | Compare `balance` with `resyn2` on the same input. When depths tie, compare node count and runtime. |
| Did refactoring help? | Compare the first two passes with the first three. Run both variants to the end to see whether the difference persists. |
| Would a second round help? | Apply the whole script again to its own output. Identical statistics alone do not establish identical structure or convergence. |
| Already working in GIA? | `resyn2` operates on the ordinary network. Check workspace and port correspondence first. For GIA with choices, record direct [&if](gia-if.md) results before any conversion that might discard alternatives. |

## Options

Use `resyn2` on its own. The script defines no options, positional arguments or iteration count. To tune one pass, edit the corresponding command in the expanded sequence.

## Pitfalls

- **Inspect the definition with `alias resyn2`.** Calling `resyn2 -h` may execute nine passes before printing the help for `balance`. The alias expander runs the semicolon-terminated commands first and leaves extra arguments for the final command.
- If `alias resyn2` prints nothing, check whether ABC loaded the standard `abc.rc` on startup. You can also run `source abc.rc` from the directory containing the file. Redefining aliases such as `rw` changes the sequence.
- AND count and logic depth describe the current AIG. To compare LUT counts or timing, map the variants under the same settings and constraints.

## Source and further reading

### From alias to handlers

Start at line 111 of `abc.rc`. Searching for a dedicated `Abc_CommandResyn2` misses the interpreter path. Rows 4a to 4c are alternate branches.

| Step | Function | What to inspect |
|---|---|---|
| 1 | [`Cmd_CommandExecute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdApi.c#L193-L217) | Split input at semicolons, expand aliases and dispatch the final segment. |
| 2 | [`CmdApplyAlias`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375) | Expand short names recursively. Dispatch each terminated command immediately and stop on error. |
| 3 | [`CmdCommandDispatch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L96-L165) | Look up the handler and call it. Each pass receives the current network left by its predecessor. |
| 4a | [`Abc_CommandBalance → Abc_NtkBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L214-L249) | On the default AND path, build the balanced network and install the result. |
| 4b | [`Abc_CommandRewrite → Abc_NtkRewrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L893-L974) | Read the switches and pass the zero-gain policy to the rewriting engine. |
| 4c | [`Abc_CommandRefactor → Abc_NtkRefactor`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L1007-L1127) | Select cone limits and the gain policy, then refactor. |

### Paper and revision

[DAG-Aware AIG Rewriting](https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_rwr.pdf) describes how sharing affects the value of a rewrite and discusses resyn2 as a synthesis flow. The [official overview](https://people.eecs.berkeley.edu/~alanmi/abc/abc.htm) explains why ABC combines passes. The ten commands here come from the pinned resource file.


- [Definition of `resyn2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L109-L115) · [`b`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L28) · [`rw`, `rwz`, `rf` and `rfz`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L81-L84)
- [Inspecting aliases](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541-L572) · [Alias expansion and execution order](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmdUtils.c#L270-L375)
- [Registration of the three operations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L103-L109) · [Automatic conversion in the first pass](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L219-L239)
