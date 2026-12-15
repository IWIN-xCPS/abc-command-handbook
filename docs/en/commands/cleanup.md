# `cleanup`

[简体中文](../../zh/commands/cleanup.md)

On logic networks `cleanup` removes dangling logic. On structurally hashed AIGs it removes unused inputs and zero outputs by default and rebuilds port names.

![An unused internal AND → Trace back from outputs → Keep the live branch · The drawing shows a logic network. The lower AND drives no output. On hashed AIGs, cleanup can instead remove unused inputs and constant-zero outputs.](../figures/cleanup.svg)

## When to use

To drop dangling logic while keeping the original interface, check that you have a logic network and run `cleanup` (alias `cl`) before [`strash`](strash.md). Once you have an AIG, use it only when interface changes are acceptable. For constant propagation or buffer removal see [`sweep`](sweep.md).

## Quick start

```abc
read examples/pilot.blif
print_stats
cleanup
print_stats
```

All logic nodes in this design reach outputs. The message `Cleanup removed 0 dangling nodes.` agrees with both measurements of `nd = 14`.

```abc
read examples/pilot.blif
strash
print_io
cleanup
print_io
print_stats
```

Run it again on an AIG. The log shows zero removals in both port categories, yet `print_io` shows input `a` becoming `pi0` and output `match` becoming `po0`. The count `i/o = 10/3` alone hides this change.

## How it works

### Two different problems under one command

In a logic network, traversal backward from combinational outputs marks the nodes needed to compute them. Unvisited internal nodes can disappear. For example, an unused `t = a ∧ b` contributes to no output. This path ignores `-i` and `-o`.

In a structurally hashed AIG, ABC first checks primary inputs with no fanout and then primary outputs directly driven by constant 0. Suppose the inputs are `a, b, c`, the outputs are `a ∧ b`, `0` and `1`, and `c` is unused. The default removes `c` and the second output. The constant-one output remains. Register inputs and outputs fall outside these two categories of removable ports.

| AIG invocation | Interface behavior |
|---|---|
| `cleanup -i` | Keep every primary input and still remove zero outputs. |
| `cleanup -o` | Keep every primary output and still remove unused inputs. |
| `cleanup -i -o` | Disable both operations, print a diagnostic and duplicate the network. |

The first two forms still rename ports.

## Options

`cleanup [-iovh]`. Each occurrence of a switch flips its setting.

| Option | Default | Effect |
|---|---|---|
| `-i` | On | Remove fanout-free primary inputs. Pass once to keep them. AIG only. |
| `-o` | On | Remove constant-zero primary outputs. Pass once to keep them. AIG only. |
| `-v` | On | Print removal counts. Pass once to silence them. |
| `-h` | — | Show usage. |

## Pitfalls

- Name-based constraints, test vectors and verification scripts may need adjustment. Keep the original input and the before/after `print_io` listings.
- In the second example the port counts and order have been checked, so [`cec -n examples/pilot.blif`](cec.md) can compare by position. If ports disappeared or ordering is uncertain, establish the correspondence before using `-n`.

## Source and further reading

- [Short alias cl](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/abc.rc#L30)
- [Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L106)
- [Abc_CommandCleanup dispatches by network representation](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L343-L417)
- [Abc_NtkCleanup removes dangling logic](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcSweep.c#L478-L489)
- [Abc_NtkDarCleanupAig selects interface cleanup operations](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L4734-L4757)
- [Aig_ManCiCleanup and Aig_ManCoCleanup filter ports](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/aig/aigMan.c#L314-L365)
- [Abc_NtkFromAigPhase rebuilds the network and port names](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcDar.c#L597-L659)
