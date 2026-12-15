# `scleanup`

[简体中文](../../zh/commands/scleanup.md)

Clean redundant registers and unused logic from a sequential AIG. Compare register and node counts before and after.

![Both registers start at 0 → Next states differ → Both registers survive · In safe.blif, en = 1 takes 00 to 10. Equal initial values alone cannot justify merging q and r.](../figures/scleanup.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

Aliases and shortcuts · `scl`

## Quick start

```abc
read examples/flows/safe.blif
strash
scleanup
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    2  and =      3  lev =  1
```

## How it works

The two registers start identically but have different next-state functions. Both registers and all three ANDs remain after this pass.

Register outputs supply the present state and their inputs define the next state. Identical combinational logic can produce different traces under different reset values.

## Options

```text
scleanup [-cenmFSvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-c` | sweep stuck-at latches detected by ternary simulation | yes |
| `-e` | merge equal latches (same data inputs and init states) | yes |
| `-n` | toggle preserving latch names | yes |
| `-m` | toggle using hybrid ternary/symbolic simulation | no |
| `-F num` | the number of first frames simulated symbolically | 1 |
| `-S num` | the number of frames when symbolic saturation begins | 512 |
| `-v` | toggle verbose output | no |
| `-w` | toggle very verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Separate ports from register boundaries. Track state correspondence and check changes under sequential semantics.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L121) · [`Abc_CommandSeqCleanup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2629)

Symbols in the handler · [`Abc_NtkDarLatchSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2711)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
