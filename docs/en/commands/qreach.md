# `qreach`

[简体中文](../../zh/commands/qreach.md)

Iterate image computations on a combinational transition relation to derive unreachable states. Supply paired present- and next-state variables.

![Transition relation → Iterate forward images → Unreachable states](../figures/qreach.svg)

## When to use

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`qrel`](qrel.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
qrel
qreach -I 8
print_stats
```

Example output

```text
Fixed point is reached!
product                       : i/o =    2/    1  lat =    0  and =      1  lev =  1
```

## How it works

The message `Fixed point is reached!` means another image step adds no states. The only unreachable interlock state is `11`.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
qreach [-I num] [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-I num` | the number of image computations to perform | 256 |
| `-v` | toggle printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L108) · [`Abc_CommandQuaReach`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L299)

Symbols in the handler · [`Abc_NtkReachability`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L303) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L339)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`qrel`](qrel.md) · [Glossary](../glossary.md)
