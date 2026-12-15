# `int`

[简体中文](../../zh/commands/int.md)

Extract interpolants from unsatisfiable unrollings to approximate reachable states and prove safety.

![UNSAT unrolling → Separate prefix from error → Approximate reachable states](../figures/int.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
int -F 4
```

Example output

```text
Property proved.  Time =     0.02 sec
```

## How it works

An interpolant covers the reachable prefix while separating the error suffix. Here `Property proved.` reports that the safety proof reached its termination condition.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
int [-CFTK num] [-LI file] [-irtpomcgbqkdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-C num` | the limit on conflicts for one SAT run | 0 |
| `-F num` | the limit on number of frames to unroll | 0 |
| `-T num` | the limit on runtime per output in seconds | 0 |
| `-K num` | the number of steps in inductive checking | 1 |
| `-L file` | the log file name | no logging |
| `-I file` | the file name for dumping interpolant | "invar.aig" |
| `-r` | toggle rewriting of the unrolled timeframes | no |
| `-t` | toggle adding transition into the initial state | no |
| `-p` | toggle using original Pudlak's interpolation procedure | no |
| `-o` | toggle using optimized Pudlak's interpolation procedure | no |
| `-m` | toggle using MiniSat-1.14p (now, Windows-only) | no |
| `-c` | toggle using inductive containment check | yes |
| `-g` | toggle using bias for global variables using SAT | no |
| `-b` | toggle using backward interpolation (works with -t) | no |
| `-q` | toggle using property in two last timeframes | no |
| `-k` | toggle solving each output separately | no |
| `-d` | toggle dropping (replacing by 0) SAT outputs (with -k is used) | no |
| `-i` | toggle dumping interpolant/invariant into a file | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L116) · [`Abc_CommandBmcInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1714)

Symbols in the handler · [`Abc_NtkDarBmcInter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1721) · [`Inter_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1723) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1856) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1882) · [`Abc_NtkCombinePos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L1884)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
