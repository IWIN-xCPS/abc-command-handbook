# `&icheck`

[简体中文](../../zh/commands/gia-icheck.md)

Run a specialized induction check over a selected number of frames and search for a smaller sufficient set of next-state functions.

![Bounded transition frames → Select next-state functions → Check the induction step](../figures/gia-icheck.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&icheck -M 2 -T 2 -v
```

Example output

```text
Solving M-inductiveness for design interlock with 3 AND nodes and 2 flip-flops with direct natural flop order:
I =    0 :  AIG =      12.  SAT vars =      48.  SAT conf =       9.  S =     2. (100.00 %)  Time =     0.00 secI =    1 :  AIG =      12.  SAT vars =      48.  SAT conf =      11.  S =…
I =    0 :  AIG =      18.  SAT vars =      67.  SAT conf =      14.  S =     1. ( 50.00 %)  Time =     0.00 secI =    1 :  AIG =      18.  SAT vars =      67.  SAT conf =      16.  S =…
```

## How it works

`-M 2` requests a two-frame induction check. Use `-d` to list the selected set and compare which next-state functions survive different register traversal orders.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&icheck [-MT num] [-esrbdvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-M num` | the number of timeframes used for induction | 1 |
| `-T num` | approximate global runtime limit in seconds | 0 |
| `-e` | toggle using empty set of next-state functions | no |
| `-s` | toggle searching for a minimal subset | yes |
| `-r` | toggle searching in the reverse order | no |
| `-b` | toggle searching in backward order from POs | no |
| `-d` | toggle printing out the resulting set | no |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L147) · [`Abc_CommandAbc9ICheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5319)

Symbols in the handler · [`Bmc_PerformISearch`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5385) · [`Bmc_PerformICheck`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5387)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
