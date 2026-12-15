# `ind`

[简体中文](../../zh/commands/ind.md)

Check the inductive step of k-induction. Establish the initial cycles separately to prove safety from reset.

![Base case at reset → Derive both next-state bits → Their product stays zero · For safe.blif, one next-state bit requires en and the other requires its complement. They cannot both be 1, so one induction step suffices for this argument.](../figures/ind.svg)

## When to use

The example works on an AND-inverter graph (AIG) in the ordinary workspace.

Before running the example · [`read`](read.md) → [`strash`](strash.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
ind -F 3
```

Example output

```text
Networks are equivalent.  Time =     0.01 sec
```

## How it works

The interlock’s next-state bits require `en` and `¬en` respectively. They cannot both be high, establishing one-step preservation of safety.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
ind [-FCT num] [-uaxvwh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the max number of timeframes | 0 |
| `-C num` | the max number of conflicts by SAT solver | 0 |
| `-T num` | the limit on runtime per output in seconds | 0 |
| `-u` | toggle adding uniqueness constraints on demand | no |
| `-a` | toggle adding uniqueness constraints always | no |
| `-x` | toggle returning CEX to induction for the top frame | no |
| `-v` | toggle printing verbose information | no |
| `-w` | toggle printing additional verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L118) · [`Abc_CommandInduction`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2335)

Symbols in the handler · [`Abc_NtkDarInduction`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2347)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
