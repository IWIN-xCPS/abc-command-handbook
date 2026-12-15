# `&kind`

[简体中文](../../zh/commands/gia-kind.md)

Try bounded k-induction from zero-initialized registers. A frame limit can leave the property undecided if induction does not close.

![Zero initial state → Check first k steps → Attempt induction](../figures/gia-kind.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&kind -F 4
```

Example output

```text
Kind result = UNSATISFIABLE.  K = 1.  SAT calls = 1.  Time = 0.001000 sec.
```

## How it works

The `-F 4` option caps the search. Here `UNSATISFIABLE` with `K = 1` means induction closed at the first step, so the remaining depths were unnecessary.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&kind [-FCN <num>] [-T <sec>] [-svh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | maximum induction depth | 4 |
| `-C <num>` | conflicts per query (0 = unlimited) | 2000 |
| `-N <num>` | maximum input AND count (0 = unlimited) | 200000 |
| `-T <sec>` | total time limit, rounded up to ms (0 = unlimited) | 0.25 |
| `-s` | toggle silent result reporting | no |
| `-v` | toggle reporting each proof obligation | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L136) · [`Abc_CommandAbc9Kind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4174)

Symbols in the handler · [`Cec_ManKindSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4179) · [`Abc_CexFreeP`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4224) · [`Cec_GiaKind`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L4228)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
