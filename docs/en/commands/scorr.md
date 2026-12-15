# `scorr`

[简体中文](../../zh/commands/scorr.md)

Use multi-step induction to validate sequential equivalences and merge internal signals that agree on reachable states.

![Two next-state functions → Their product is zero → Remove the unused cone · In safe.blif, bad starts at 0. Opposite requirements on en keep it at 0, so the sole output can become constant.](../figures/scorr.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
scorr -F 2
print_stats
```

Example output

```text
interlock                     : i/o =    1/    1  lat =    0  and =      0  lev =  0
```

## How it works

The interlock output stays low in every reachable state. This example reduces its cone to a constant with `lat = 0` and `and = 0` while retaining one output port.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
scorr [-PQFCLSIVMNXRB <num>] [-cmplkodsefqvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-P num` | max partition size (0 = no partitioning) | 0 |
| `-Q num` | partition overlap (0 = no overlap) | 0 |
| `-F num` | number of time frames for induction (1=simple) | 1 |
| `-C num` | max number of conflicts at a node (0=inifinite) | 1000 |
| `-L num` | max number of levels to consider (0=all) | 0 |
| `-S num` | additional simulation frames for c-examples (0=none) | 2 |
| `-I num` | iteration number to stop and output SR-model (-1=none) | -1 |
| `-V num` | min var num needed to recycle the SAT solver | 5000 |
| `-M num` | min call num needed to recycle the SAT solver | 250 |
| `-N num` | number of last POs treated as constraints (0=none) | 0 |
| `-X num` | the number of iterations of little or no improvement | 0 |
| `-R num` | the number used to skip some constraints | 0 |
| `-B num` | the limit on the size of constraints to skip | 0 |
| `-c` | toggle using explicit constraints | no |
| `-m` | toggle full merge if constraints are present | no |
| `-p` | toggle aligning polarity of SAT variables | no |
| `-l` | toggle doing latch correspondence | no |
| `-k` | toggle doing constant correspondence | no |
| `-o` | toggle doing 'PO correspondence' | no |
| `-d` | toggle dynamic addition of constraints | no |
| `-s` | toggle local simulation in the cone of influence | no |
| `-e` | toggle dumping disproved internal equivalences | no |
| `-f` | toggle dumping proved internal equivalences | no |
| `-q` | toggle quitting when PO is not a constant candidate | no |
| `-v` | toggle verbose output | no |
| `-w` | toggle printout of flop equivalences | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L117) · [`Abc_CommandSeqSweep2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1889)

Symbols in the handler · [`Abc_NtkDarSeqSweep2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1894) · [`Ssw_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L1898) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2123)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
