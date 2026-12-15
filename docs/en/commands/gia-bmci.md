# `&bmci`

[简体中文](../../zh/commands/gia-bmci.md)

Experiment with bounded checking and optional ternary simulation on a sequential GIA with initialization classes.

![Initial state classes → Explore bounded traces → Inspect failure candidates · X leaves a bit unknown. Without the initialization array the checker exits before simulation.](../figures/gia-bmci.svg)

## When to use

Ordinary sequential graphs may lack this array.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
&bmci -F 5 -W 2
```

## How it works

Ternary simulation uses an unknown value for unresolved bits. The message `Init array is not given` means the command returned before simulation began.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&bmci [-FWT num] [-svh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F num` | the number of timeframes | 1000 |
| `-W num` | the number of machine words | 1000 |
| `-T num` | approximate global runtime limit in seconds | 0 |
| `-s` | toggles using ternary simulation | no |
| `-v` | toggles printing verbose information | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L148) · [`Abc_CommandAbc9Bmci`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5417)

Symbols in the handler · [`Gia_ManBmciTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L5419)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [Glossary](../glossary.md)
